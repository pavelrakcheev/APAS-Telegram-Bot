# ISS Profile Mini App

This canary snapshot displays an ISS profile and allows the signed-in Telegram user to update four preferences. It is not a public deployment guide.

## Private local evaluation

- Install the packages in this directory's `requirements.txt` in an isolated environment. Use synthetic profiles and a separate test bot; never add real user data, Telegram launch data, or credentials to a repository or image.
- Supply `APAS_TELEGRAM_INIT_DATA_KEY` through the server environment or a secret manager. It is the 64-character hexadecimal HMAC-SHA-256 of the test bot token, with `WebAppData` as the HMAC key. Keep the derived key server-side. It is sensitive and must not go into a URL, a log, client code, or a public file. The raw bot token is not needed by this service.
- Launch the Mini App through Telegram. The private routes require fresh signed launch data; reopen from Telegram if the session has expired. If the key is absent or invalid, profile and settings remain inaccessible.
- Keep the data store outside public assets. A shared JSON file is a canary limitation and is not suitable for concurrent production operation; deployment requires a separate data-storage and privacy review.

See [Telegram's validation specification](https://core.telegram.org/bots/webapps#validating-data-received-via-the-mini-app) for details.
