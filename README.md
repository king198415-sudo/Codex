# ElevenLabs API Example

A small Python command-line example that calls the ElevenLabs Text to Speech API and saves the returned audio to an MP3 file.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
export ELEVENLABS_API_KEY="your_api_key_here"
```

## Free connectivity check

Before using a key or making a text-to-speech request, verify DNS, TLS, and HTTP
connectivity to the ElevenLabs API endpoint:

```bash
python elevenlabs_tts.py --check-connectivity
```

This sends a `GET` request to the API base URL without an API key. Any HTTP
status code confirms that the network path is working; it does not request audio
generation and therefore does not consume text-to-speech quota.

## Usage

```bash
python elevenlabs_tts.py "Hello from ElevenLabs" --output hello.mp3
```

By default, the script uses ElevenLabs' sample voice ID `JBFqnCBsd6RMkjVDRZzb`, model `eleven_multilingual_v2`, and output format `mp3_44100_128`.

You can override them:

```bash
python elevenlabs_tts.py "你好，這是 ElevenLabs API。" \
  --voice-id JBFqnCBsd6RMkjVDRZzb \
  --model-id eleven_multilingual_v2 \
  --output speech.mp3
```
