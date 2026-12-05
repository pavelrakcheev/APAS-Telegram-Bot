# APAS use cases

APAS combines a multi-provider AI chat with **ISS** (Intelligence Social System), an experimental profile layer. These scenarios describe the historical `0.1.0-canary` code and how to exercise it in an isolated test with synthetic accounts and mocked provider responses. They are not a public deployment guide. See the [security policy](https://github.com/pavelrakcheev/APAS-Telegram-Bot/blob/main/SECURITY.md) before considering any runtime evaluation.

## 1. Compare answers without leaving Telegram

**Scenario:** A tester wants a short explanation of a Git concept from two AI providers. Open the model menu with `/models`, choose an available model, and ask, “Explain the difference between merge and rebase in two sentences.” Switch models and send the same prompt again.

**What APAS does:** It sends each turn through the selected provider adapter and returns that provider's reply in Telegram. This is a manual comparison, not a simultaneous comparison or an automatic ranking. The historical menu does not guarantee that a model or provider still accepts requests. [Model picker](https://github.com/pavelrakcheev/APAS-Telegram-Bot/blob/main/Commands/models.py) · [Provider adapters](https://github.com/pavelrakcheev/APAS-Telegram-Bot/tree/main/Models/)

## 2. Try the guest path before making an ISS profile

**Scenario:** A first-time tester wants to see how the bot feels without setting up a profile. Follow the guest path and try a short, non-personal prompt such as, “Give me three names for a fictional book club.”

**What APAS does:** Guest mode limits which commands and actions are available; it is not equivalent to a registered ISS account and does not guarantee anonymous use. This is useful for reviewing onboarding and command restrictions with a synthetic account. [Guest flow](https://github.com/pavelrakcheev/APAS-Telegram-Bot/blob/main/Commands/guest.py) · [Onboarding](https://github.com/pavelrakcheev/APAS-Telegram-Bot/blob/main/Commands/start.py)

## 3. Create and share a fictional ISS profile

**Scenario:** Two testers make fictional profiles, choose usernames, and find or share one profile inside Telegram.

**What APAS does:** The prototype lets testers create a profile, find a username, and open a profile from a shared link. Friend requests and direct in-bot messaging are placeholders in this snapshot. Do not enter real names, locations, or other personal data in a test. [ISS overview](https://github.com/pavelrakcheev/APAS-Telegram-Bot/blob/main/Commands/iss.py) · [Profile flow](https://github.com/pavelrakcheev/APAS-Telegram-Bot/blob/main/Commands/profile.py)

## 4. Report a bot problem from the same chat

**Scenario:** A mocked provider returns an empty reply. A tester opens `/report` and describes the steps using an invented prompt and no account data.

**What APAS does:** It collects a report inside the bot; this is separate from filing a GitHub issue. For contributions to this repository, follow the [contribution guide](https://github.com/pavelrakcheev/APAS-Telegram-Bot/blob/main/CONTRIBUTING.md) and report security issues privately. [In-bot report flow](https://github.com/pavelrakcheev/APAS-Telegram-Bot/blob/main/Commands/report.py)

## Not ready for a public demo

The ISS.ME Mini App and APAS Connect are experimental components, not prerequisites for these scenarios. These examples do not establish that the current live bot, model list, or external services work.
