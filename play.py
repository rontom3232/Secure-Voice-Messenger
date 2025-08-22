import simpleaudio as sa
import wave

print("🔊 Playing decrypted audio...")

# Open the WAV file
with wave.open("audio/decrypted_message.wav", "rb") as wav_file:
    audio_data = wav_file.readframes(wav_file.getnframes())

# Play using simpleaudio
play_obj = sa.play_buffer(audio_data,
                          num_channels=wav_file.getnchannels(),
                          bytes_per_sample=wav_file.getsampwidth(),
                          sample_rate=wav_file.getframerate())

play_obj.wait_done()
