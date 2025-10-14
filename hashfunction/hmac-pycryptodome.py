from Crypto.Hash import HMAC, SHA256, SHA384, SHA512
from cryptography.hazmat.primitives import hashes, hmac

#송신자 HMAC 생성
secret = b"ddjdjswm"
message = b"hello taekang"

h = HMAC.new(secret, digestmod=SHA256)
h.update(message)
hmacex = h.hexdigest()
print("HMAC-pycryptodome:", hmacex) #크리토돔을 사용
#송신자 -> 수신자:meesage, hmac

#수신자 HMAC검증
h1 = HMAC.new(secret, digestmod=SHA256)
h1.update(message)
try:
  h.hexverify(hmacex)
  print("메시지 검증성공")
except ValueError:
  print("메세지 검증실패")


h = hmac.HMAC(secret, hashes.SHA256())
h.update(message)
signature = h.finalize()
print("HMAC-cryptography:", signature.hex()) #크리토그래피 사용 