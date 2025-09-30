from cryptography.hazmat.primitives import hashes, hmac
from cryptography.exceptions import InvalidSignature


#1. MAC 생성 (송신자)
key = 'superscretkey8792873493'.encode('utf-8')
message = 'message authentication code test. 메세지 인증코드 테스트'
h = hmac.HMAC(key, hashes.SHA256())
h.update(message.encode('utf-8'))
signature = h.finalize()
print('Key: ', key)
print('Message: ', message)
print('HMAC: ', signature.hex())

# 송신자 -> 수신자 전송 (message, signature)

# HMAC 검증(수신자)
key = 'superscretkey8792873493'.encode('utf-8')
message = 'message authentication code test. 메세지 인증코드 테스트'
try:
  h = hmac.HMAC(key, hashes.SHA256())
  h.update(message.encode('utf-8'))
  h.verify(signature)
  print('검증성공')
except InvalidSignature:
  print("검증실패: 서명이 유효하지 않습니다.")

