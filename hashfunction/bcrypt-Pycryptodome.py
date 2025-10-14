from base64 import b64decode
from Crypto.Hash import SHA256
from Crypto.Protocol.KDF import bcrypt, bcrypt_check

#사용자 등록
password = b"fkwodkdwmd"
bcrypthash = bcrypt(password, 12)
print("password hash:", bcrypthash)

#로그인 
try:
  result = bcrypt_check(password, bcrypthash)
  print("로그인 성공")
except ValueError:
  print("로그인 실패")