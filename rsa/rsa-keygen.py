from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives import serialization


def format_large_number(n):
  return f"{n:,}"

# rsa 키생성
private_key = rsa.generate_private_key(public_exponent=65537, key_size=1024)
public_key = private_key.public_key()

# 개인키 파라미터 추출
private_numbers = private_key.private_numbers()
public_numbers = private_key.public_key().public_numbers()

# 주요 RSA 파라미터 출력
print("=== RSA 키 파라미터 ===")
print(f'P: {format_large_number(private_numbers.p)}')
print(f'Q: {format_large_number(private_numbers.q)}')

print("\n2. 공개키 정보")
print(f"N (modulus = P * Q): {format_large_number(public_numbers.n)}")
print(f"E (public exponent): {public_numbers.e}")

print("\n3. 개인키 정보")
print(f"D (private exponent): {format_large_number(private_numbers.d)}")

# PEM 형식 키 출력
print("\n=== PEM 형식 키 ===")
print("\n1. 개인키 (PKCS#8, 비밀번호로 암호화)")
pem_private = private_key.private_bytes(
    encoding=serialization.Encoding.PEM,
    format=serialization.PrivateFormat.PKCS8,
    encryption_algorithm=serialization.BestAvailableEncryption(b'mypassword')
)
print(pem_private.decode())
print("\n2. 공개키 (SubjectPublicKeyInfo)")
pem_public = private_key.public_key().public_bytes(
    encoding=serialization.Encoding.PEM,
    format=serialization.PublicFormat.SubjectPublicKeyInfo
)
print(pem_public.decode())