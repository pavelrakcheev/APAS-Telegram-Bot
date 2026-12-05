# Quickstart: try APAS offline

See what switching between two AI providers looks like with the same prompt. This
example uses deterministic Groq and Gemini **mocks**, not Telegram or the live
providers. It does not import or verify the production bot's router.

### Start from an empty folder

You need Python 3.10 or later. Check your version with `python3 --version` (or
`py -3 --version` on Windows). Clone the repository with Git:

```bash
git clone --depth 1 https://github.com/pavelrakcheev/APAS-Telegram-Bot.git
cd APAS-Telegram-Bot
python3 examples/provider_switch_demo.py
```

On Windows, use `py -3 examples/provider_switch_demo.py` if `python3` is unavailable.
If you do not have Git, use **Code → Download ZIP** on the repository page,
extract the archive, and open a terminal in the extracted folder that contains
`examples/`. Then run the same Python command.

An internet connection is needed to download the repository. After that, no
network access, package installation, `.env`, API keys, or Mac is needed.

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
