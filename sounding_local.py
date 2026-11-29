import re
import numpy as np
import soundfile as sf
import ollama
from kokoro import KPipeline
import warnings
warnings.filterwarnings("ignore") 

# 1. Generate the dialogue with a local LLM (swap in any Ollama model name)
prompt = (
    "Write a short 6-line podcast intro between two speakers for 'AI Literacy Lab'. "
    "Format every line exactly as 'Speaker 1: ...' or 'Speaker 2: ...'. No other text."
)
resp = ollama.chat(model="llama3.2:latest", messages=[{"role": "user", "content": prompt}])
script = resp["message"]["content"]
print(script)

# Or skip the LLM and write your own:
# script = """Speaker 1: Hello, everyone! Welcome to AI Literacy Lab.
# Speaker 2: Hello Swathy, what are we going to discuss today?"""

# 2. Map speakers to voices
voices = {"Speaker 1": "af_heart", "Speaker 2": "am_adam"}
pipeline = KPipeline(lang_code="a")  # American English
SAMPLE_RATE = 24000

# 3. Synthesize line by line and join with a short pause
pause = np.zeros(int(0.3 * SAMPLE_RATE), dtype=np.float32)
audio_parts = []

for line in script.splitlines():
    m = re.match(r"(Speaker [12]):\s*(.+)", line.strip())
    if not m:
        continue
    speaker, text = m.groups()
    for _, _, audio in pipeline(text, voice=voices[speaker]):
        audio_parts.append(np.asarray(audio, dtype=np.float32))
    audio_parts.append(pause)

sf.write("ai_literacy_lab_intro_revised.wav", np.concatenate(audio_parts), SAMPLE_RATE)
print("Saved ai_literacy_lab_intro_revised.wav")