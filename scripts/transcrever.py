"""Transcreve um arquivo de áudio para texto com marcação de tempo.

Uso: python transcrever.py AUDIO.wav SAIDA.txt
Requer: pip install faster-whisper
"""
import sys
from faster_whisper import WhisperModel

if len(sys.argv) != 3:
    sys.exit("Uso: python transcrever.py AUDIO.wav SAIDA.txt")

audio, saida = sys.argv[1], sys.argv[2]
modelo = WhisperModel("small", device="cpu", compute_type="int8")
trechos, info = modelo.transcribe(audio, vad_filter=True)
linhas = [f"[{t.start:06.1f}s] {t.text.strip()}" for t in trechos]
with open(saida, "w", encoding="utf-8") as f:
    f.write(f"idioma: {info.language}\n" + "\n".join(linhas))
print(f"Transcrição salva em {saida}")
