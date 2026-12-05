# Working on APAS

APAS is an MIT-licensed Python Telegram bot with several model providers and an experimental ISS profile layer. Treat `0.1.0-canary` as a development snapshot, not as a live deployment recipe. Start with [README.md](README.md), the [offline quickstart](docs/QUICKSTART.md), and the [use cases](docs/USE_CASES.md).

## Fast, credential-free start

From the repository root, use Python 3.12 (the CI version):

```sh
python3 examples/provider_switch_demo.py
python3 -m unittest discover -s tests -p test_offline_provider_demo.py
```

The demo compares two deterministic simulated providers. No packages, tokens, Telegram account, or network are needed for the demo. This does not start the production Telegram entry point or exercise real provider adapters. Do not start `main.py` merely to inspect the code.

## Find the right entry point

| What you are changing | Where to start |
| --- | --- |
| Telegram command or callback | `main.py` for registration; `Commands/` for the handler |
| Model selection and provider behavior | `Commands/models.py`, then the relevant adapter in `Models/`; mock requests at the adapter boundary |
| Guest/ISS onboarding and profiles | `Commands/guest.py`, `Commands/start.py`, `Commands/profile.py`, and the corresponding tests |
| Private ISS Mini App | `Mini App/app.py`, its templates, and `tests/test_mini_app_identity.py`; keep server-side identity checks intact |
| Maintenance and limitations | [Contributing](CONTRIBUTING.md), [Security](SECURITY.md), and [Changelog](CHANGELOG.md) |

Keep the desktop bridge out of routine bot setup. Do not assume it is supported just because it is present in the repository.

## Change and verify

- Work in a task branch. Read the actual handler and its existing tests before changing behavior. Keep the patch focused and add a regression test for each fix.
- If the full Python suite is needed, use an isolated virtual environment. Install `requirements.txt`, `requirements-dev.txt`, and the Flask version pinned in the test job in [CI](.github/workflows/ci.yml), then run `python -m pytest -q`. This dependency installation may use the package index; the tests should use fixtures or mocked providers, not live API calls.
- Use only synthetic accounts and fixtures. Do not read, upload, or commit live chat logs, real profiles, launch/session data, or keys. Never place secrets in source, screenshots, issue reports, or chat. Do not copy real data into `data/` or `Chats/` as fixtures.
- Do not contact live services, deploy, publish packages, or enable an integration unless the maintainer explicitly requests that step. Do not work around failing authorization or expose debug data to get a test passing.
- In the PR, state which commands ran and what they proved. Distinguish an offline demo, a mocked regression, and an end-to-end live check; do not claim one proves another. Keep security reports private as described in [SECURITY.md](SECURITY.md).
