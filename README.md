# AI Literacy Lab Text-to-Speech

A collection of Python examples that generate an AI Literacy Lab introduction as a WAV audio file. The project supports both Google's Gemini text-to-speech API and a fully local Kokoro/Ollama workflow.

## Requirements

- Python 3.12
- Internet access for Gemini API generation
- [Ollama](https://ollama.com/) for local LLM-generated dialogue
- `eSpeak NG` for Kokoro speech synthesis
- Windows PowerShell or a compatible terminal

## Project Files

| File | Description |
| --- | --- |
| `Generate_SoundLocally.py` | Generates a fixed two-speaker dialogue with Kokoro voices. |
| `sounding_local.py` | Uses Ollama to generate dialogue, then synthesizes it with Kokoro. |
| `Studio_Voice_generation.py` | Generates audio through the Gemini API. |
| `ai_literacy_lab_intro.wav` | Example output audio file. |

## Setup

Open a terminal in the project directory.

### 1. Create and activate a virtual environment

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python --version
```

The final command should report Python 3.12.

### 2. Install dependencies

For the local Kokoro examples:

```powershell
python -m pip install --upgrade pip
python -m pip install numpy soundfile kokoro ollama
```

Install eSpeak NG and ensure the `espeak-ng` command is available on `PATH`.

For the Gemini API example, also install:

```powers
python -m pip install google-genai
```

### 3. Configure Ollama

Start Ollama and download the model used by `sounding_local.py`:

```powershell
ollama pull llama3.2:latest
```

### 4. Configure the Gemini API key

Set the API key for the current PowerShell session:

```powershell
$env:GEMINI_API_KEY="your-api-key"
```

The key must be available as `GEMINI_API_KEY` in the environment when running `Studio_Voice_generation.py`. Do not commit API keys or the `.env` file to source control.

## Usage

### Fixed local dialogue

This example uses Kokoro directly and does not require an LLM:

```powershell
python Generate_SoundLocally.py
```

Output: `ai_literacy_lab_intro.wav`

### LLM-generated local dialogue

This example asks the local Ollama `llama3.2:latest` model to create a six-line podcast intro and synthesizes it with two Kokoro voices:

```powershell
python sounding_local.py
```

Output: `ai_literacy_lab_intro.wav`

### Gemini text-to-speech

Set `GEMINI_API_KEY`, then run:

```powershell
python Studio_Voice_generation.py
```

Before running, update the transcript and output filename in `Studio_Voice_generation.py` if needed. The script uses the `Koda` prebuilt voice and saves the returned audio as a generated file with `ENTER_FILE_NAME` as the default filename stem.

## Audio Configuration

The Kokoro examples use American English (`lang_code="a"`), a 24 kHz sample rate, and these voice mappings:

| Speaker | Voice |
| --- | --- |
| Speaker 1 | `af_heart` |
| Speaker 2 | `am_adam` |

The fixed example adds a 0.4-second pause between lines. The Ollama example adds a 0.3-second pause.

## Troubleshooting

- **`espeak-ng` is missing:** Install eSpeak NG and reopen the terminal so `PATH` changes are loaded.
- **Ollama model is unavailable:** Run `ollama pull llama3.2:latest`, then retry.
- **Gemini returns no audio:** Confirm that `GEMINI_API_KEY` is set in the current shell and that the configured Gemini model and voice are available to the account.
- **Python package installation fails:** Confirm the virtual environment uses Python 3.12 and retry with `python -m pip install --upgrade pip`.

## Security

Never place a real API key directly in source code or commit `.env` files containing credentials. Use a local environment variable or a supported secrets mechanism.
