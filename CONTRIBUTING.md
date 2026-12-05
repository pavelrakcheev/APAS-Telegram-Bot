# Contributing to APAS

APAS is an experimental canary snapshot. Documentation corrections, regression tests that use synthetic data, and small fixes with clear verification are particularly welcome.

## Before opening a pull request

1. Read the [project overview](README.md) and the [security policy](SECURITY.md).
2. Keep the change focused. Use fixtures or mocked APIs so a reviewer does not need a real Telegram account, production tokens, or user records.
3. For code changes, check the affected files and run relevant tests in an isolated environment. In the PR, state exactly what you checked and what remains unverified.
4. Describe the change, why it is needed, and how to review it. Link an existing issue if one exists.

Never commit credentials, private messages, exported user data, or screenshots that contain personal information.

## Reporting problems

- For non-security bugs or ideas, use [GitHub Issues](https://github.com/pavelrakcheev/APAS-Telegram-Bot/issues). Include the version and a minimal example using invented data.
- Report security issues **privately** as described in [SECURITY.md](SECURITY.md). Do not test against a live deployment or other people's accounts.
