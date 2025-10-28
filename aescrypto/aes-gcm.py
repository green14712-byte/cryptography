import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

data = b"a secret message"
aad = b"eirjfjdiejdjfjwj"
key = AESGCM.generate_key(bit_length=128)
print("data:", data)
print("add:", aad)
print("key:", key.hex())

aesgcm = AESGCM(key)
nonce = os.urandom(12)
ct = aesgcm.encrypt(nonce, data, aad)
print("ciphertext:", ct.hex()) 
print("nonce:", nonce.hex()) 

#복호화 (수신자)
aesgcm = AESGCM(key)
decrypted = aesgcm.encrypt(nonce, ct, aad)
print("decrypted:", decrypted)


