# JOAT (Jack Of All Trades) - Desktop AI Agent

JOAT is a locally running, voice-activated AI desktop agent built with Python.
It uses Ollama for local LLM inference, Faster-Whisper for high-quality local Speech-to-Text, and Edge-TTS (with an offline fallback) for Text-to-Speech.

Currently, it implements a floating Orb UI that listens for its wake word and responds to your queries.

## Prerequisites (Windows)

1. **Python**: Ensure you have Python 3.8+ installed.
2. **Ollama**: Ensure Ollama is installed and running on your machine.
3. **Pull the LLM**: Open your terminal/command prompt and pull the `gemma` model:
   ```bash
   ollama pull gemma:2b
   ```
   *(Note: you can use `gemma` or `gemma:7b` depending on your PC's capabilities, just adjust `MODEL_NAME` in `joat/llm.py` if necessary. We default to `gemma:2b` for speed).*

## Installation

1. Clone or download this repository.
2. Create a virtual environment (recommended):
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```
3. Install the required Python packages:
   ```bash
   pip install -r requirements.txt
   ```

## Running JOAT

Start the main script:

```bash
python joat/main.py
```

### How to use:
1. The app runs invisibly in the background.
2. Say **"Joat"** (pronounced like "joke" with a 't', or just "jot") to wake it up.
3. A **Green Orb** will appear on your screen, indicating it is listening. Speak your query.
4. The Orb turns **Orange** while the AI thinks.
5. The Orb turns **Purple** while the AI speaks the answer back to you.
6. The Orb disappears when idle.
