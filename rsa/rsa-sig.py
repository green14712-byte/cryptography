from cryptography.hazmat.primitives.asymmetric import rsa, padding, utils
from cryptography.hazmat.primitives import hashes

# 키생성
private_key = rsa.generate_private_key(public_exponent=65537, key_size= 2048)
public_key = private_key.public_key()

# 전달할메세지
message = "message to be sgined. 서명할 메세지..."
print("Message: ", message)

chosen_hash = hashes.SHA256()
hasher = hashes.Hash(chosen_hash)
hasher.update(message.encode('utf-8'))
digest = hasher.finalize() # 해시값이 바이트로 나옴
print('Digest: ', digest.hex())

# 개인키로 사인
signature = private_key.sign(digest, padding.PSS(mgf=padding.MGF1(hashes.SHA256()),salt_length=padding.PSS.MAX_LENGTH),utils.Prehashed(chosen_hash))

print('Signature: ', signature.hex())
# 서명자 --> 검증자 (message, signature)

#검증자의 서명인증
message1 = message
chosen_hash = hashes.SHA256()
hasher = hashes.Hash(chosen_hash)
hasher.update(message1.encode('utf-8'))
digest = hasher.finalize() # 해시값이 바이트로 나옴
public_key.verify(signature, digest, padding.PSS(mgf=padding.MGF1(hashes.SHA256()),salt_length=padding.PSS.MAX_LENGTH),utils.Prehashed(chosen_hash))
print('서명 검증 성공')   