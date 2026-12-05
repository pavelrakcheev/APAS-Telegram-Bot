<p align="center">
  <img src="assets/covers/apas-logo-cover.png" alt="APAS" width="520">
</p>

# APAS

**One Telegram chat for multiple AI providers, plus an experimental social layer.**

APAS (Adaptive Analytic Predictive System) is a Python-based Telegram bot that brings Groq, Google Gemini, and YandexGPT into one interface. A small early pilot used the bot mainly to try different AI providers. Some testers also created **ISS** (Intelligence Social System) profiles and explored the in-bot social features.

[Use cases](docs/USE_CASES.md) · [Architecture](docs/ARCHITECTURE.md) · [Roadmap](ROADMAP.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [License](LICENSE)

> [!WARNING]
> **0.1.0-canary is a historical prototype, not a production-ready release.** It has unresolved security and privacy issues, and providers may have changed since this snapshot. Do not expose it to the public internet or use it with real user data, personal conversations, or production credentials. Review the [security policy](SECURITY.md) before considering any runtime evaluation.

## What's in this repository

| Component | Purpose and status |
| --- | --- |
| Telegram bot | The main prototype: chat, provider selection, guest access, and ISS onboarding. Provider availability is not guaranteed. |
| ISS profiles | Early registration, profile browsing, username search, and profile sharing. Messaging and friend actions are placeholders in this snapshot. |
| ISS.ME | A Flask-based Telegram Mini App prototype for profiles and settings. Not ready for public deployment. |
| APAS Connect | Separate experimental desktop components. Not required to study the Telegram bot and not part of a recommended setup. |

## Try APAS offline

Run the [offline quickstart](docs/QUICKSTART.md) to compare two simulated providers. No tokens, packages, or Telegram account are required. If you are working with a coding agent, start with [AGENTS.md](AGENTS.md).

## Start with the code

- [main.py](main.py) registers Telegram handlers and dispatches messages.
- [Commands/](Commands/) contains bot commands and the ISS onboarding and profile flows.
- [Models/](Models/) contains provider-specific adapters.
- [Mini App/](Mini%20App/) contains the Flask web client.
- [tests/](tests/) contains the test suite. A local reading or a documentation-only change does not establish that the live bot works.

For contributors, start with the [architecture overview](docs/ARCHITECTURE.md) and check the [contribution guide](CONTRIBUTING.md). Use synthetic data and mocked providers when testing individual components; do not use the historical demo or run this snapshot with real accounts.

## Development credit

APAS was developed by **Pavel Rakcheev** with help from **ChatGPT Codex**. Codex was used as a development tool; this is an independent project and is not affiliated with or endorsed by OpenAI.

The code is available under the [MIT License](LICENSE).
