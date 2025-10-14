import os
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
salt = os.urandom(16)

#key derive (송신자가 암호화에 사용할 키) 송신자 컴
kdf = Scrypt(salt=salt, length=32, n=2**14, r=8, p=1)
key = kdf.derive(b'my password dbxorkd')
print('key:', key.hex())
#암호문 전달, salt값을 수신자에게 전달해야함

#key verify (수신자가 복호화에 사용하는 키) 수신자 컴
kdf = Scrypt(salt=salt, length=32, n=2**14, r=8, p=1)
#kdf.verify(b'my password dbxorkd', key)
#print('검증성공') 송신자와 수신자의 파라미터가 같아야됨
key = kdf.derive(b'my password dbxorkd')
print('key:', key.hex())
#암호문 복호화