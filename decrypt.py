from Crypto.Cipher import AES, PKCS1_OAEP
from Crypto.PublicKey import RSA
import os

# 📁 Ensure folders exist
os.makedirs("audio", exist_ok=True)
os.makedirs("keys", exist_ok=True)

# 📂 File paths
encrypted_file = "audio/encrypted_message.aes"
decrypted_file = "audio/decrypted_message.wav"
private_key_path = "keys/private.pem"
encrypted_aes_key_path = "keys/encrypted_aes_key.bin"

# 🔐 Load RSA private key
with open(private_key_path, "rb") as f:
    private_key = RSA.import_key(f.read())

# 🔓 Load encrypted AES key
with open(encrypted_aes_key_path, "rb") as f:
    encrypted_aes_key = f.read()

# 🔓 Decrypt AES key
rsa_cipher = PKCS1_OAEP.new(private_key)
aes_key = rsa_cipher.decrypt(encrypted_aes_key)

# 📥 Read encrypted audio data
with open(encrypted_file, "rb") as f:
    encrypted_data = f.read()

iv = encrypted_data[:16]
cipher = AES.new(aes_key, AES.MODE_CFB, iv)
decrypted_data = cipher.decrypt(encrypted_data[16:])

# 💾 Save decrypted audio
with open(decrypted_file, "wb") as f:
    f.write(decrypted_data)

print(f"✅ Decrypted audio saved to {decrypted_file}")
