import sounddevice as sd
from scipy.io.wavfile import write
import os
from pydub import AudioSegment

# === Settings ===
duration = 5  # seconds
sample_rate = 44100
output_dir = "audio"
wav_file = os.path.join(output_dir, "message.wav")
mp3_file = os.path.join(output_dir, "message.mp3")

# === Create output folder if it doesn't exist ===
os.makedirs(output_dir, exist_ok=True)

# === Record audio ===
print("🎙️ Recording... Speak now.")
recording = sd.rec(int(duration * sample_rate), samplerate=sample_rate, channels=2, dtype='int16')
sd.wait()
write(wav_file, sample_rate, recording)
print(f"✅ WAV file saved: {wav_file}")

# === Set ffmpeg path explicitly ===
AudioSegment.converter = r"D:\SecureVoiceMessenger\ffmpeg\bin\ffmpeg.exe"
AudioSegment.ffprobe = r"D:\SecureVoiceMessenger\ffmpeg\bin\ffprobe.exe"

# === Convert to MP3 ===
try:
    sound = AudioSegment.from_wav(wav_file)
    sound.export(mp3_file, format="mp3")
    print(f"✅ MP3 file saved: {mp3_file}")
except Exception as e:
    print("❌ Error during MP3 conversion:", e)
