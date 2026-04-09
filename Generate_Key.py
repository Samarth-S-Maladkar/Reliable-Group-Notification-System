#you can generate a key for fernet encryption/decryption here and use it in the project.

from cryptography.fernet import Fernet
print(Fernet.generate_key())