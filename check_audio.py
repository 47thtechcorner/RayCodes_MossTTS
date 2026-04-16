import soundfile as sf
import os

path = 'generated_audio/moss_tts_nano_output.wav'
if os.path.exists(path):
    data, samplerate = sf.read(path)
    print(f"Sample rate: {samplerate}")
    print(f"Channels: {data.shape[1] if len(data.shape) > 1 else 1}")
    print(f"Dtype: {data.dtype}")
    print(f"Shape: {data.shape}")
else:
    print("File not found")
