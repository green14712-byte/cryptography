from Crypto.Protocol.KDF import PBKDF2
from Crypto.Hash import SHA256
from Crypto.Random import get_random_bytes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes

#Pycryptodome을 이용
password = "Hash, pdkf2, 한글 패스워드".encode("utf-8")
salt = get_random_bytes(16)

keys = PBKDF2(password, salt, 32, 10000, hmac_hash_module=SHA256)
print('key:', keys.hex())

#cryptography를 이용
kdf = PBKDF2HMAC(
  algorithm=hashes.SHA256(),
  length=32,
  salt=salt,
  iterations=10000,
)
key = kdf.derive(password)
print('key:', key.hex())
