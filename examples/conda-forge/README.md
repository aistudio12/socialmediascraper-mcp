# SocialMediaScraper conda recipe verification

Provider-maintained packaging preparation, with AI assistance. This directory is not a conda-forge feedstock, accepted contribution, or published conda package. Check the actual workflow result and staged-recipes PR separately before assuming installation is available.

[SocialMediaScraper](https://socialmediascraper.org/) · [API documentation](https://socialmediascraper.org/docs/) · [20 scenario guides](https://github.com/aistudio12/socialmediascraper-mcp/blob/724ae6103d7f12b5212e3e60ad5399f2b64fd36e/docs/skills/index.md)

The proposed noarch Python recipe builds the existing v0.1.1 source distribution from the original GitHub development release. SHA256: `ecb7e7465fb0eb18f6c569f171acdd4666fd7577f8543c901f5744f35b32556e`. It does not need a PyPI publication and does not change adapter code. Build and runtime dependencies come from conda-forge, with no default Anaconda channels, vendored dependencies, or provider secrets.

The manual **Conda recipe installation verification** workflow uses a standard public Ubuntu runner. It lints the v1 recipe, builds the checksummed source, runs packaged imports and real stdio checks, installs the resulting artifact into another isolated environment, checks its package channels, and removes that environment. The [completed Ubuntu run](https://github.com/aistudio12/socialmediascraper-mcp/actions/runs/46626553569) tested source `cd324a8339ac0fdc65e7c8d8f79adb9dacb04445`: all steps passed. Real stdio markers report 12 unique assertions on Python 3.15.2 and the same 12 on a separate Python 3.11.18 installation. Direct conda metadata checks verified all 70 installed records came from conda-forge or the local built artifact, with zero defaults channels; isolated-environment removal also passed. The original two failed test-harness runs remain public. This is not 24 distinct assertions. No local conda installation is required.

The original `test_stdio.py` exercises the installed console entry point: initialization, the four Python tools (`list_operations`, `describe_operation`, `preview_request`, `execute_request`), the dated 197-operation catalog, synthetic previews and costs, unknown/invalid inputs, and explicit disabled execution. Both test processes lack a provider key and keep paid execution disabled. Repeating the same checks in a second environment does not create additional unique test cases. This does not validate Windows/macOS, GUI/model clients, hosted OAuth, provider data, or live paid execution.

The MIT client is free software. Actual social-data execution requires separate provider credentials, payment and explicit opt-in. The dated catalog can differ from current provider fields/prices. A local process budget is not an account-level billing cap. Synthetic example handle `synthetic_conda` is not captured user data. The Python tool names differ from the Node implementation; do not substitute Node arguments or response fields.

If accepted and subsequently built into conda-forge, users can install from that channel. No command claiming an already available conda-forge package is supplied here. The working current source/development-archive installation remains documented in the repository and official site.

Recipe/test/documentation additions retain the repository MIT license; upstream conda-forge infrastructure keeps its own license. A staged-recipes PR is an application until review/merge and channel publication are separately verified.

## Review request

[staged-recipes PR #35921](https://github.com/conda-forge/staged-recipes/pull/35921) is open for review. The recipe maintainer confirmation is posted through aistudio12. Upstream first-contributor workflow approval and review are separate from the successful provider-repository CI. Until merge and actual channel publication are verified, do not assume `conda install -c conda-forge socialmediascraper-mcp` works. No Homebrew/Scoop result is being reused as a conda test.
