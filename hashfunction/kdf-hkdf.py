import os
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives import hashes
salt = os.urandom(16)
info = b"dkfkeidsd"

#key derive (송신자가 암호화에 사용할 키) 송신자 컴
hkdf = HKDF(algorithm=hashes.SHA256(), salt=salt, length=32, info=info)
key = hkdf.derive(b'my password dbxorkd')
print('key:', key.hex())
#암호문 전달, salt값을 수신자에게 전달해야함

#key verify (수신자가 복호화에 사용하는 키) 수신자 컴
hkdf = HKDF(algorithm=hashes.SHA256(), salt=salt, length=32, info=info)
#kdf.verify(b'my password dbxorkd', key) 송신자와 수신자의 파라미터가 같아야됨
print('검증성공') 
key = hkdf.derive(b'my password dbxorkd')
print('key:', key.hex())
#암호문 복호화