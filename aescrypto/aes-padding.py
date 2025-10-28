import os
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives import padding

# 1. 대칭키 생성 (AES-256 사용을 위한 32바이트 키)
# os.urandom은 보안적으로 강력한 난수를 생성합니다.
key = os.urandom(32) # 256비트 AES 키 (32바이트)
print(f"생성된 AES 키 (Hex): {key.hex()}")

# 2. 초기화 벡터 (IV) 생성 (AES는 16바이트 IV 필요)
# IV는 암호화할 때마다 고유해야 합니다. 암호문과 함께 전달되어야 합니다.
iv = os.urandom(16)
print(f"생성된 IV (Hex): {iv.hex()}")

# 3. 암호화할 메시지 (바이트 형태여야 합니다)
message = "이것은 hazmat 레이어를 이용한 비밀 메시지입니다.".encode('utf-8')
print(f"\n원본 메시지: {message.decode('utf-8')}")

# 4. 패딩 (Padding) 추가
# 블록 암호는 블록 크기(AES는 16바이트)의 배수여야 합니다.
# PKCS7 패딩은 가장 일반적인 패딩 방법입니다.
padder = padding.PKCS7(algorithms.AES.block_size).padder()
padded_data = padder.update(message) + padder.finalize()
print(f"패딩된 데이터 길이: {len(padded_data)} 바이트")

# 5. 암호화 객체 생성 및 암호화 수행
# Cipher(algorithm, mode, backend)
cipher = Cipher(algorithms.AES(key), modes.CBC(iv), backend=default_backend())
encryptor = cipher.encryptor()
encrypted_message = encryptor.update(padded_data) + encryptor.finalize()
print(f"암호화된 메시지 (Hex): {encrypted_message.hex()}")

# 6. 복호화 객체 생성 및 복호화 수행
decryptor = cipher.decryptor()
decrypted_padded_message = decryptor.update(encrypted_message) + decryptor.finalize()

# 7. 패딩 제거 (Unpadding)
unpadder = padding.PKCS7(algorithms.AES.block_size).unpadder()
decrypted_message = unpadder.update(decrypted_padded_message) + unpadder.finalize()
print(f"복호화된 메시지: {decrypted_message.decode('utf-8')}")

# 8. 복호화된 메시지가 원본 메시지와 동일한지 확인
assert message == decrypted_message, "복호화된 메시지가 원본 메시지와 다릅니다!"
print("\n복호화 성공: 복호화된 메시지가 원본 메시지와 동일합니다.")