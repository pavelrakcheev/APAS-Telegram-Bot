# APAS roadmap

APAS is building a small, reusable example of multi-provider AI in Telegram. The first goal is for someone outside the project to understand the bot, try it without credentials, and make a focused contribution. The current canary is not a production release.

| Priority | Outcome | How to tell it is done |
| --- | --- | --- |
| 1. Reproducible first run | An offline demo compares two simulated providers from a fresh checkout. | Someone can follow the documented command with only Python, without creating an account or adding keys. Demo tests are part of CI. |
| 2. First outside contribution | A contributor can report a problem, locate the relevant code, and submit a small fix. | English contribution notes and issue forms describe the workflow. The maintainer can point to at least one independent setup attempt and a follow-up improvement if feedback was provided. |
| 3. Reusable provider boundary | Adding an adapter does not require redesigning the Telegram command handlers. | The interface documents provider selection, errors and timeouts; a sample adapter and fake tests demonstrate that contract without paid services. Add real providers only when there is a use case and a maintainer. |
| 4. Small tagged release | Give adopters a version they can cite and retry. | CI passes, release notes describe changes and known limits, and the guide distinguishes offline validation from any isolated Telegram smoke test. Do not tag an unstable snapshot as production-ready. |

## Good first contributions

- Suggest one additional fake prompt and an assertion that demonstrates provider switching.
- Follow the offline guide from a clean checkout and report the first unclear step.
- Improve an example or add a regression case for a normal provider error using only synthetic data.

Please share only evidence you can substantiate. Public issue reports must not contain credentials, private messages, or personal data. Private security reports go through [SECURITY.md](SECURITY.md).

ISS and the desktop bridge remain experimental. A public deployment requires a separate data-storage and privacy review. See [Contributing](CONTRIBUTING.md) and [Changelog](CHANGELOG.md).