import asyncio
import json
import os
import sys
import unittest
from decimal import Decimal
from unittest.mock import patch

from mcp import Client
from mcp.client.stdio import StdioServerParameters
from socialmediascraper_mcp import server as app


class OfflineTests(unittest.TestCase):
    youtube_operations = ["youtube_profile", "youtube_channel_videos", "youtube_channel_playlists",
                          "youtube_channel_lives", "youtube_channel_community_posts", "youtube_shorts"]

    def test_documented_youtube_channel_id_is_accepted_offline(self):
        with patch("urllib.request.build_opener", side_effect=AssertionError("unexpected network")):
            for name in self.youtube_operations:
                with self.subTest(operation=name):
                    plan = app.preview_request(name, {"channel_id": "UC_example_channel"}, "youtube-plan-001")
                    self.assertIn("channel_id=UC_example_channel", plan["url"])

    def test_youtube_unknown_input_spelling_and_empty_alternatives_rejected(self):
        for name in self.youtube_operations:
            for parameters in [{"channelId": "UC_example_channel"}, {}, {"channel_id": ""}]:
                with self.subTest(operation=name, parameters=parameters), self.assertRaises(ValueError):
                    app.preview_request(name, parameters, "youtube-plan-002")

    def test_raw_youtube_metadata_is_preserved_in_descriptions(self):
        description = app.describe_operation("youtube_channel_videos")
        self.assertEqual(description["x-required-any-of"], [["channelId", "handle"]])
        self.assertEqual(description["resolved_required_any_of"], [["channel_id", "handle"]])
        self.assertEqual(app.OPERATIONS["youtube_channel_videos"]["x-required-any-of"], [["channelId", "handle"]])

    def test_ambiguous_or_missing_metadata_mapping_is_rejected(self):
        op = {"x-required-any-of": [["channelID"]]}
        with self.assertRaises(ValueError):
            app.required_alternatives(op, {"properties": {"channel_id": {}, "channel-id": {}}})
        with self.assertRaises(ValueError):
            app.required_alternatives(op, {"properties": {"handle": {}}})

    def test_all_bundled_alternatives_resolve_to_documented_fields(self):
        for name, op in app.OPERATIONS.items():
            with self.subTest(operation=name):
                schema = app.input_schema(op)
                groups = app.required_alternatives(op, schema)
                self.assertTrue(all(field in schema["properties"] for group in groups for field in group))

    def test_discovery_pagination_and_status(self):
        self.assertEqual(app.list_operations(limit=100)["total"], 197)
        rows = app.list_operations(platform="reddit")["operations"]
        self.assertTrue(rows)
        self.assertTrue(all("reddit" in row["platforms"] for row in rows))
        self.assertEqual(app.list_operations(offset=197)["operations"], [])
        self.assertIn("x-live-status", app.describe_operation("tiktok_profile"))

    def test_no_network_in_discovery_and_preview(self):
        with patch("urllib.request.build_opener", side_effect=AssertionError("unexpected network")):
            app.list_operations()
            app.describe_operation("tiktok_profile")
            plan = app.preview_request("tiktok_profile", {"handle": "example"}, "preview-1234")
        self.assertEqual(plan["estimated_usd"], "0.002444000")
        self.assertEqual(plan["url"], app.ORIGIN + "/v1/tiktok/profile?handle=example")

    def test_invalid_requests(self):
        cases = [("unknown", {}, "valid-key-1"),
                 ("tiktok_profile", {}, "valid-key-1"),
                 ("tiktok_profile", {"handle": "x", "api_key": "secret"}, "valid-key-1"),
                 ("tiktok_profile", {"handle": "x"}, "bad\r\nkey"),
                 ("reddit_post_comments_post", {"url": "https://reddit.com/x", "sort": "best"}, "valid-key-1")]
        for args in cases:
            with self.subTest(args=args), self.assertRaises(ValueError):
                app.preview_request(*args)

    def test_post_and_query_encoding(self):
        plan = app.preview_request("reddit_post_comments_post", {"url": "https://reddit.com/r/test/comments/id", "sort": "confidence"}, "post-test-1")
        self.assertEqual(plan["method"], "POST")
        self.assertEqual(plan["body"]["sort"], "confidence")
        self.assertNotIn("?", plan["url"])
        plan = app.preview_request("tiktok_profile", {"handle": "a&b?#"}, "url-test-1")
        self.assertTrue(plan["url"].endswith("handle=a%26b%3F%23"))

    def test_invalid_money(self):
        for value in ["NaN", "Infinity", "-1", "bad"]:
            with self.subTest(value=value), self.assertRaises(ValueError):
                app.money(value)


class ExecutionTests(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        app.RESERVED = Decimal("0")
        app.ATTEMPTS.clear()
        self.env = {"SOCIALMEDIASCRAPER_API_KEY": "test-only-not-a-real-key",
                    "SOCIALMEDIASCRAPER_ENABLE_PAID_REQUESTS": "true",
                    "SOCIALMEDIASCRAPER_PROCESS_BUDGET_USD": "0.002444000"}

    async def call(self, key="execute-test-1", **kwargs):
        args = dict(operation_id="tiktok_profile", parameters={"handle": "example"},
                    idempotency_key=key, confirmed_estimated_usd="0.002444000",
                    confirmed_price_version="2026-11-23.retail-1", confirm_paid_request=True)
        args.update(kwargs)
        return await app.execute_request(**args)

    async def test_default_off_and_zero_budget(self):
        with patch.dict(os.environ, {}, clear=True), patch.object(app, "send") as sender:
            with self.assertRaises(ValueError):
                await self.call()
            sender.assert_not_called()
        with patch.dict(os.environ, {**self.env, "SOCIALMEDIASCRAPER_PROCESS_BUDGET_USD": "0"}, clear=True), patch.object(app, "send") as sender:
            with self.assertRaises(ValueError):
                await self.call()
            sender.assert_not_called()

    async def test_exact_budget_duplicate_and_concurrent_limit(self):
        with patch.dict(os.environ, self.env, clear=True), patch.object(app, "send", return_value={"http_status": 200}) as sender:
            await self.call()
            for key in ["execute-test-1", "execute-test-2"]:
                with self.assertRaises(ValueError):
                    await self.call(key)
            self.assertEqual(sender.call_count, 1)
        app.RESERVED = Decimal("0")
        app.ATTEMPTS.clear()
        with patch.dict(os.environ, self.env, clear=True), patch.object(app, "send", return_value={"http_status": 200}) as sender:
            results = await asyncio.gather(self.call("parallel-111"), self.call("parallel-222"), return_exceptions=True)
            self.assertEqual(sum(isinstance(x, ValueError) for x in results), 1)
            self.assertEqual(sender.call_count, 1)

    async def test_approval_and_price_confirmation(self):
        with patch.dict(os.environ, self.env, clear=True), patch.object(app, "send") as sender:
            for kwargs in [{"confirm_paid_request": False}, {"confirmed_estimated_usd": "0"}, {"confirmed_price_version": "other"}]:
                with self.subTest(kwargs=kwargs), self.assertRaises(ValueError):
                    await self.call(**kwargs)
            sender.assert_not_called()

    async def test_unknown_outcome_keeps_reservation(self):
        with patch.dict(os.environ, self.env, clear=True), patch.object(app, "send", return_value={"error": "unknown outcome"}):
            await self.call()
            self.assertEqual(app.RESERVED, Decimal("0.002444000"))
            with self.assertRaises(ValueError):
                await self.call("next-key-123")


class HTTPTests(unittest.TestCase):
    def test_headers_redaction_and_post_body(self):
        class Response:
            status = 200
            def __enter__(self): return self
            def __exit__(self, *args): return False
            def read(self, limit): return json.dumps({"sample": "test-secret-value"}).encode()
        class Opener:
            def open(self, request, timeout):
                self.request = request
                self.timeout = timeout
                return Response()
        opener = Opener()
        plan = app.preview_request("reddit_post_comments_post", {"url": "https://reddit.com/x"}, "http-test-1")
        with patch("urllib.request.build_opener", return_value=opener):
            result = app.send(plan, "test-secret-value")
        self.assertEqual(opener.request.get_header("X-api-key"), "test-secret-value")
        self.assertEqual(opener.request.get_header("Idempotency-key"), "http-test-1")
        self.assertEqual(json.loads(opener.request.data), plan["body"])
        self.assertEqual(result["data"]["sample"], "[REDACTED_API_KEY]")

    def test_redirect_disabled(self):
        self.assertIsNone(app.NoRedirect().redirect_request(None, None, 302, "", {}, "https://other.example"))


class ProtocolTests(unittest.IsolatedAsyncioTestCase):
    async def test_in_memory_protocol(self):
        async with Client(app.mcp) as client:
            tools = await client.list_tools()
            self.assertEqual({t.name for t in tools.tools}, {"list_operations", "describe_operation", "preview_request", "execute_request"})
            result = await client.call_tool("list_operations", {"platform": "youtube", "limit": 2})
            self.assertFalse(result.is_error)
            self.assertTrue(result.structured_content)

    async def test_actual_stdio_transport(self):
        parameters = StdioServerParameters(command=sys.executable, args=["-m", "socialmediascraper_mcp.server"],
                                           env={"SOCIALMEDIASCRAPER_ENABLE_PAID_REQUESTS": "false"})
        async with Client(parameters) as client:
            result = await client.call_tool("preview_request", {"operation_id": "tiktok_profile", "parameters": {"handle": "example"}, "idempotency_key": "stdio-test-1"})
            self.assertFalse(result.is_error)
            result = await client.call_tool("execute_request", {"operation_id": "tiktok_profile", "parameters": {"handle": "example"}, "idempotency_key": "stdio-test-2", "confirmed_estimated_usd": "0.002444000", "confirmed_price_version": "2026-11-23.retail-1", "confirm_paid_request": True})
            self.assertTrue(result.is_error)


if __name__ == "__main__":
    unittest.main()
