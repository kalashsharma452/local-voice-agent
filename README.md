# local_voice_agent

local_voice_agent is a local voice assistant pipeline that records speech from a microphone, transcribes it with Whisper, sends the transcript to a locally served Ollama model, and speaks the generated answer back through a local text-to-speech engine.

The project is designed to run without cloud API keys once the local models and dependencies are installed.

## Workflow

```text
Microphone input
  -> sounddevice audio capture
  -> Whisper speech-to-text
  -> LangChain prompt and chat history
  -> Ollama local LLM response
  -> local text-to-speech synthesis
  -> speaker playback
```

## Technologies

- **Python**: Main application runtime.
- **sounddevice**: Microphone capture and audio playback.
- **NumPy**: Raw audio conversion and array handling.
- **OpenAI Whisper**: Local speech-to-text transcription.
- **LangChain**: Prompt templating and conversation memory.
- **Ollama**: Local LLM serving.
- **pyttsx3**: Lightweight local text-to-speech backend used by the current app.
- **ChatterBox TTS**: Optional advanced TTS implementation available in `tts.py`.
- **Rich**: Terminal formatting and progress indicators.

## Requirements

- Python 3.11 or newer
- A working microphone and speaker
- Ollama installed and running locally
- An Ollama model pulled, such as `gemma3`

## Installation

```bash
pip install -r requirements.txt
python -c "import nltk; nltk.download('punkt')"
ollama pull gemma3
```

## Usage

```bash
python app.py
```

Optional arguments:

```bash
python app.py --model gemma3
python app.py --save-voice
python app.py --exaggeration 0.7 --cfg-weight 0.3
python app.py --voice path/to/voice_sample.wav
```

## Project Structure

```text
app.py                    Main voice assistant loop
tts_simple.py             Lightweight pyttsx3 TTS backend
tts.py                    ChatterBox-based TTS backend
requirements.txt          Full dependency list
requirements_minimal.txt  Minimal dependency list
pyproject.toml            Python project metadata
uv.lock                   uv dependency lock file
```

## Runtime Flow

1. The app loads the Whisper `base.en` model.
2. The user presses Enter to start recording.
3. Audio is captured through `sounddevice`.
4. The captured audio is converted to a NumPy float array.
5. Whisper transcribes the audio into text.
6. LangChain formats the user message with conversation history.
7. Ollama generates a local model response.
8. The response is converted to speech.
9. The generated audio is played back through the speakers.

## Notes

- Ollama must be running at `http://localhost:11434`.
- The default model in `app.py` is `gemma3`.
- The current app imports `tts_simple.py`, so it uses `pyttsx3` unless changed to import `tts.py`.
- ChatterBox support is present for experiments with richer TTS features.

## Attribution

This project is a modified derivative of an MIT-licensed local voice assistant implementation. The license file preserves the original copyright notice and adds modification ownership.

## Resources

- [ChatterBox TTS](https://github.com/resemble-ai/chatterbox)
- [Ollama](https://ollama.ai)
- [Whisper](https://github.com/openai/whisper)