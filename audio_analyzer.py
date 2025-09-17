
import torch
from transformers import pipeline

try:
    audio_detector = pipeline("audio-classification", model="MelodyMachine/Deepfake-audio-detection-V2")
    print("Audio analysis model loaded successfully.")
except Exception as e:
    print(f"Error loading audio analysis model: {e}")
    audio_detector = None

def analyze_audio_content(audio_path):
    if audio_detector is None:
        raise RuntimeError("Audio analysis model is not available.")

    preds = audio_detector(audio_path)
    best = max(preds, key=lambda x: x['score'])
    label = best['label']
    score = best['score']

    decision = "Real" if label.lower() == "bonafide" else "Fake"

    return {"decision": decision, "confidence": score}