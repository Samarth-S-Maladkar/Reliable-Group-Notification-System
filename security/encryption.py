# uses AES (Advanced Encryption Standard) symmetric encryption via the Python cryptography library (Fernet)

from cryptography.fernet import Fernet

# shared key between server and clients
KEY = b'j5YLNHnal5Wfn_tjMLLtmdfvSPKWTxOFXhRiugYthLk='

cipher = Fernet(KEY)

def encrypt_message(message: str) -> bytes:
    return cipher.encrypt(message.encode())

def decrypt_message(data: bytes) -> str:
    return cipher.decrypt(data).decode()