"""Dependency-free checks for the offline provider-switch example."""

import subprocess
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

from examples.provider_switch_demo import DemoRouter, build_transcript

DEMO = Path(__file__).resolve().parents[1] / "examples" / "provider_switch_demo.py"


class OfflineProviderDemoTest(unittest.TestCase):
    def test_same_prompt_reaches_both_mock_providers(self):
        with patch("socket.socket", side_effect=AssertionError("network is not allowed")):
            first, groq, gemini = build_transcript("Offline test").splitlines()

        self.assertIn("no Telegram or external providers", first)
        self.assertTrue(groq.startswith("[Groq mock]"))
        self.assertTrue(gemini.startswith("[Gemini mock]"))
        self.assertTrue(groq.endswith("Input: Offline test"))
        self.assertTrue(gemini.endswith("Input: Offline test"))

    def test_unsupported_provider_is_rejected_without_switching(self):
        router = DemoRouter()
        with self.assertRaisesRegex(ValueError, "Unknown mock provider"):
            router.switch("Other")
        self.assertTrue(router.request("test").startswith("[Groq mock]"))

    def test_cli_runs_without_site_packages_and_is_deterministic(self):
        command = [sys.executable, "-IS", str(DEMO), "--prompt", "Local input"]
        first = subprocess.check_output(command, text=True)  # noqa: S603
        second = subprocess.check_output(command, text=True)  # noqa: S603
        self.assertEqual(first, second)
        self.assertEqual(first, build_transcript("Local input") + "\n")


if __name__ == "__main__":
    unittest.main()
