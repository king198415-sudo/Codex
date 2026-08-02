"""Tests for the ElevenLabs command-line example."""

from __future__ import annotations

import io
import os
import sys
import unittest
from unittest.mock import Mock, patch

import elevenlabs_tts


class ConnectivityCheckTests(unittest.TestCase):
    """Verify that connectivity checks never need or transmit a key."""

    @patch("elevenlabs_tts.requests.get")
    def test_check_connectivity_uses_keyless_get(self, get: Mock) -> None:
        get.return_value.status_code = 404

        self.assertEqual(elevenlabs_tts.check_connectivity(), 404)
        get.assert_called_once_with(elevenlabs_tts.API_BASE_URL, timeout=10)

    @patch("elevenlabs_tts.check_connectivity", return_value=404)
    def test_connectivity_cli_does_not_read_api_key(self, check: Mock) -> None:
        output = io.StringIO()
        with (
            patch.object(sys, "argv", ["elevenlabs_tts.py", "--check-connectivity"]),
            patch.dict(os.environ, {}, clear=True),
            patch("sys.stdout", output),
        ):
            elevenlabs_tts.main()

        check.assert_called_once_with()
        self.assertIn("no API key was sent", output.getvalue())


if __name__ == "__main__":
    unittest.main()
