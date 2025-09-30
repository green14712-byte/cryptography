import base64
import os
from cryptography.hazmat.primitives import poly1305
from cryptography.exceptions import InvalidSignature

#1.Poly1305 MAC 생성 (송신자)
key = os.urandom(32)
message = 'Message, 메세지인증코드테스트'
p = poly1305.Poly1305(key)
p.update(message.encode('utf-8'))
signature = p.finalize()
print('Key(based64):', base64.b64encode(key).decode())
print('Key:', key.hex())
print('message:', message)
print('signature:', signature.hex())

#송신자 -> 수신자 (message, signature) 전송

#CMAC 검증 (수신자)
key1 = key
try:
  p = poly1305.Poly1305(key)
  p.update(message.encode('utf-8'))
  p.verify(signature)
  print('검증성공')
except InvalidSignature:
  print('검증 실패: 서명이 유혀하지 않습니다.')