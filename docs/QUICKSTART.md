# Quickstart: try APAS offline

See what switching between two AI providers looks like with the same prompt. This
example uses deterministic Groq and Gemini **mocks**, not Telegram or the live
providers. It does not import or verify the production bot's router.

From a fresh checkout, run this from the repository root with Python 3.10 or
later (use `py -3` on Windows if `python3` is unavailable):

```bash
python3 examples/provider_switch_demo.py
```

No keys, `.env`, network access, package installation, or Mac are required to run
the demo. The checkout needs to be downloaded first.

Expected output:

```text
APAS offline demo: mock responses only; no Telegram or external providers.
[Groq mock] A first mock provider answered this prompt. Input: What can APAS demonstrate offline?
[Gemini mock] A different mock provider answered the same prompt. Input: What can APAS demonstrate offline?
```

To try your own local text or run the demo tests:

```bash
python3 examples/provider_switch_demo.py --prompt "Show my options"
python3 -m unittest discover -s tests -p test_offline_provider_demo.py
```

For the real bot's architecture, see [ARCHITECTURE.md](ARCHITECTURE.md). Live deployment is out of this quickstart's scope; review the [security policy](https://github.com/pavelrakcheev/APAS-Telegram-Bot/blob/main/SECURITY.md) before considering it.

*Built with assistance from ChatGPT Dots.*
