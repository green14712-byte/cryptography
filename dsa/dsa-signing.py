from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import dsa
from cryptography.hazmat.primitives.asymmetric import utils
# 1. DSA 개인 키 생성
private_key = dsa.generate_private_key(
    key_size=1024,
)
# 2. 메시지 준비 (서명할 원본 데이터)
message = "A message I want to sign. DSA 서명 테스트"
print('Message: ', message)
# 3. 해시 계산
chosen_hash = hashes.SHA256()
hasher = hashes.Hash(chosen_hash)
hasher.update(message.encode('utf-8')) 
digest = hasher.finalize()
print('Digest: ', digest.hex())
# 4. 개인 키로 메시지 서명
signature = private_key.sign(
    digest,
    utils.Prehashed(chosen_hash)
)
print('Signature: ', signature.hex())
# 5. 공개 키로 서명 검증  
public_key = private_key.public_key()
public_key.verify(
    signature,
    digest,
    utils.Prehashed(chosen_hash)
)
print('서명 검증 성공') 