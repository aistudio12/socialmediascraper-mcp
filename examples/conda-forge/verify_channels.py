"""Check actual installed conda records, without assuming CLI JSON formatting."""
import json
from pathlib import Path
import sys
from urllib.parse import urlsplit

records = [json.loads(p.read_text()) for p in (Path(sys.prefix) / "conda-meta").glob("*.json")]
assert records, "No installed conda metadata found"
own = [r for r in records if r["name"] == "socialmediascraper-mcp"]
assert len(own) == 1 and own[0]["version"] == "0.1.1", "Expected built package is absent"
for record in records:
    url = urlsplit(record["url"])
    if record["name"] == "socialmediascraper-mcp":
        assert url.scheme == "file" and "/conda-output/" in url.path, record
    else:
        assert url.scheme == "https" and url.hostname == "conda.anaconda.org", record
        assert url.path.startswith("/conda-forge/"), record
print("CONDA_CHANNELS_OK " + json.dumps({
    "installedRecords": len(records), "defaults": 0,
    "versions": {r["name"]: r["version"] for r in records},
}, sort_keys=True))
