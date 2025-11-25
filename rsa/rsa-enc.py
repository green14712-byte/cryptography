from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes, serialization
def generate_keys():
    
# 암호화 복호화

    """RSA 키 쌍 생성"""
    private_key = rsa.generate_private_key(
        public_exponent=65537,
        key_size=2048
    )
    public_key = private_key.public_key()
    return private_key, public_key
def encrypt(public_key, message):
    """RSA 공개키로 메시지 암호화"""
    if isinstance(message, str):
        message = message.encode('utf-8')
    
    ciphertext = public_key.encrypt(
        message,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )
    return ciphertext
def decrypt(private_key, ciphertext):
    """RSA 개인키로 암호문 복호화"""
    plaintext = private_key.decrypt(
        ciphertext,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )
    return plaintext.decode('utf-8')
def save_keys(private_key, public_key, private_file="private.pem", public_file="public.pem"):
    """키를 PEM 형식으로 파일에 저장"""
    # 개인키 저장 (비밀번호로 암호화)
    with open(private_file, "wb") as f:
        f.write(private_key.private_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PrivateFormat.PKCS8,
            encryption_algorithm=serialization.BestAvailableEncryption(b"mypassword")
        ))
    
    # 공개키 저장
    with open(public_file, "wb") as f:
        f.write(public_key.public_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PublicFormat.SubjectPublicKeyInfo
        ))
def load_keys(private_file="private.pem", public_file="public.pem"):
    """PEM 파일에서 키 로드"""
    # 개인키 로드
    with open(private_file, "rb") as f:
        private_key = serialization.load_pem_private_key(
            f.read(),
            password=b"mypassword"
        )
    
    # 공개키 로드
    with open(public_file, "rb") as f:
        public_key = serialization.load_pem_public_key(f.read())
    
    return private_key, public_key
def main():
    print("=== RSA 암호화/복호화 테스트 ===")
    
    # 1. 키 생성
    print("\n1. 키 쌍 생성 중...")
    private_key, public_key = generate_keys()
    print("✅ 키 생성 완료")
    
    # 2. 키 저장
    print("\n2. 키 파일 저장 중...")
    save_keys(private_key, public_key)
    print("✅ 키 저장 완료 (private.pem, public.pem)")
    
    # 3. 암호화 테스트
    message = "안녕하세요! RSA 암호화 테스트입니다."
    print(f"\n3. 암호화 테스트")
    print(f"원본 메시지: {message}")
    
    encrypted = encrypt(public_key, message)
    print(f"암호문 (hex): {encrypted.hex()[:50]}...")
    
    # 4. 복호화 테스트
    print(f"\n4. 복호화 테스트")
    decrypted = decrypt(private_key, encrypted)
    print(f"복호화 결과: {decrypted}")
    
    # 5. 저장된 키로 테스트
    print("\n5. 저장된 키 테스트")
    loaded_private, loaded_public = load_keys()
    encrypted2 = encrypt(loaded_public, "새로운 테스트 메시지")
    decrypted2 = decrypt(loaded_private, encrypted2)
    print(f"새 메시지 복호화 결과: {decrypted2}")
if __name__ == "__main__":
    main()