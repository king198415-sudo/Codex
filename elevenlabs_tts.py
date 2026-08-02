#!/usr/bin/env python3
"""Generate speech by calling the ElevenLabs Text to Speech API."""

from __future__ import annotations

import argparse
import os
from pathlib import Path

import requests

API_BASE_URL = "https://api.elevenlabs.io/v1"
DEFAULT_VOICE_ID = "JBFqnCBsd6RMkjVDRZzb"
DEFAULT_MODEL_ID = "eleven_multilingual_v2"
DEFAULT_OUTPUT_FORMAT = "mp3_44100_128"


def check_connectivity(timeout: float = 10) -> int:
    """Make a keyless, non-billable request and return its HTTP status code."""
    response = requests.get(API_BASE_URL, timeout=timeout)
    return response.status_code


def synthesize_speech(
    text: str,
    api_key: str,
    voice_id: str = DEFAULT_VOICE_ID,
    model_id: str = DEFAULT_MODEL_ID,
    output_format: str = DEFAULT_OUTPUT_FORMAT,
) -> bytes:
    """Return generated audio bytes for the provided text."""
    url = f"{API_BASE_URL}/text-to-speech/{voice_id}"
    response = requests.post(
        url,
        headers={
            "Content-Type": "application/json",
            "xi-api-key": api_key,
        },
        params={"output_format": output_format},
        json={
            "text": text,
            "model_id": model_id,
        },
        timeout=60,
    )
    response.raise_for_status()
    return response.content


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(
        description="Call the ElevenLabs Text to Speech API and save audio output."
    )
    parser.add_argument("text", nargs="?", help="Text to convert to speech.")
    parser.add_argument(
        "--check-connectivity",
        action="store_true",
        help="Check API network access without an API key or billable request.",
    )
    parser.add_argument(
        "--output",
        default="speech.mp3",
        type=Path,
        help="Path for the generated audio file.",
    )
    parser.add_argument(
        "--voice-id",
        default=DEFAULT_VOICE_ID,
        help="ElevenLabs voice ID to use.",
    )
    parser.add_argument(
        "--model-id",
        default=DEFAULT_MODEL_ID,
        help="ElevenLabs model ID to use.",
    )
    parser.add_argument(
        "--output-format",
        default=DEFAULT_OUTPUT_FORMAT,
        help="ElevenLabs output_format query value.",
    )
    return parser.parse_args()


def main() -> None:
    """Run the CLI."""
    args = parse_args()
    if args.check_connectivity:
        status_code = check_connectivity()
        print(
            f"Connected to {API_BASE_URL} (HTTP {status_code}); "
            "no API key was sent."
        )
        return

    if not args.text:
        raise SystemExit("Provide text to synthesize or use --check-connectivity.")

    api_key = os.environ.get("ELEVENLABS_API_KEY")
    if not api_key:
        raise SystemExit("Set ELEVENLABS_API_KEY before running this script.")

    audio = synthesize_speech(
        text=args.text,
        api_key=api_key,
        voice_id=args.voice_id,
        model_id=args.model_id,
        output_format=args.output_format,
    )
    args.output.write_bytes(audio)
    print(f"Saved {len(audio)} bytes to {args.output}")


if __name__ == "__main__":
    main()
