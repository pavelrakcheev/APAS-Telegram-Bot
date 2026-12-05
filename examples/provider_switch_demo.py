"""Offline example of switching between two APAS provider labels."""

import argparse
import sys
from pathlib import Path

DEFAULT_PROMPT = "What can APAS demonstrate offline?"
MOCK_RESPONSES = {
    "Groq": "A first mock provider answered this prompt.",
    "Gemini": "A different mock provider answered the same prompt.",
}


class DemoRouter:
    """An in-memory selector, not the Telegram bot's production router."""

    def __init__(self) -> None:
        self.active_provider = "Groq"

    def switch(self, provider: str) -> None:
        if provider not in MOCK_RESPONSES:
            raise ValueError(f"Unknown mock provider: {provider}")
        self.active_provider = provider

    def request(self, prompt: str) -> str:
        return f"[{self.active_provider} mock] {MOCK_RESPONSES[self.active_provider]} Input: {prompt}"


def build_transcript(prompt: str) -> str:
    """Send the same prompt before and after the provider switch."""
    router = DemoRouter()
    first_reply = router.request(prompt)
    router.switch("Gemini")
    second_reply = router.request(prompt)
    return "\n".join(
        (
            "APAS offline demo: mock responses only; no Telegram or external providers.",
            first_reply,
            second_reply,
        )
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, prog=Path(__file__).name)
    parser.add_argument("--prompt", default=DEFAULT_PROMPT, help="Local demo text; never sent online")
    args = parser.parse_args(argv)
    sys.stdout.write(build_transcript(args.prompt) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
