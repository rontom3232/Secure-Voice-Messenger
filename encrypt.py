from Crypto.Cipher import AES, PKCS1_OAEP
from Crypto.PublicKey import RSA
from Crypto.Random import get_random_bytes
import os

# 📁 Ensure folders exist
os.makedirs("audio", exist_ok=True)
os.makedirs("keys", exist_ok=True)

# 📂 File paths
input_file = "audio/message.wav"
encrypted_file = "audio/encrypted_message.aes"
public_key_path = "keys/public.pem"
private_key_path = "keys/private.pem"
encrypted_aes_key_path = "keys/encrypted_aes_key.bin"

# 🔐 Generate RSA key pair (if not exist)
if not (os.path.exists(public_key_path) and os.path.exists(private_key_path)):
    key = RSA.generate(2048)
    with open(private_key_path, "wb") as f:
        f.write(key.export_key())
    with open(public_key_path, "wb") as f:
        f.write(key.publickey().export_key())
    print("✅ RSA key pair generated.")
else:
    print("✅ RSA key pair already exists.")

# 📥 Read input audio data
with open(input_file, "rb") as f:
    data = f.read()

# 🔑 Generate random AES key and IV
aes_key = get_random_bytes(16)  # AES-128
iv = get_random_bytes(16)
cipher = AES.new(aes_key, AES.MODE_CFB, iv)
encrypted_data = iv + cipher.encrypt(data)

# 💾 Save AES-encrypted file
with open(encrypted_file, "wb") as f:
    f.write(encrypted_data)
print(f"✅ Encrypted audio saved to {encrypted_file}")

# 🔐 Encrypt AES key with RSA public key
with open(public_key_path, "rb") as f:
    public_key = RSA.import_key(f.read())

rsa_cipher = PKCS1_OAEP.new(public_key)
encrypted_aes_key = rsa_cipher.encrypt(aes_key)

# 💾 Save encrypted AES key
with open(encrypted_aes_key_path, "wb") as f:
    f.write(encrypted_aes_key)
print(f"✅ Encrypted AES key saved to {encrypted_aes_key_path}")
