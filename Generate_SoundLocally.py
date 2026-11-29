import warnings
warnings.filterwarnings("ignore")  # must come before importing torch/kokoro

import numpy as np
import soundfile as sf
from kokoro import KPipeline

SAMPLE_RATE = 24000
PAUSE_SECONDS = 0.4
OUTPUT_FILE = "ai_literacy_lab_intro.wav"

pipeline = KPipeline(lang_code="a", repo_id="hexgrad/Kokoro-82M")  # 'a' = American English

# (voice, text) for each speaker
dialogue = [
    ("af_heart", "Welcome to AI Literacy Lab."),                        # Speaker 1
    ("am_adam",  "Hello, Swathy! What are we going to learn today?"),   # Speaker 2
]

pause = np.zeros(int(PAUSE_SECONDS * SAMPLE_RATE), dtype=np.float32)
segments = []

for voice, text in dialogue:
    for _, _, audio in pipeline(text, voice=voice, speed=1.0):
        segments.append(np.asarray(audio, dtype=np.float32))
    segments.append(pause)

final_audio = np.concatenate(segments)
sf.write(OUTPUT_FILE, final_audio, SAMPLE_RATE)
print(f"Saved {OUTPUT_FILE} ({len(final_audio) / SAMPLE_RATE:.1f} seconds)")