from cryptography.fernet import Fernet
# 1. 암호화 키 생성 (이 키는 매우 중요하며 안전하게 보관되어야 합니다!)
# Fernet.generate_key()는 Base64 URL-safe 인코딩된 32바이트의 키를 생성합니다.
key = Fernet.generate_key() 
print(f"생성된 Fernet 키: {key.decode()}") # 바이트를 문자열로 디코딩하여 출력
# 키를 사용하여 Fernet 객체 초기화
f = Fernet(key)
# 2. 암호화할 메시지 (바이트 형태여야 합니다)
message = "안녕하세요! 이것은 비밀 메시지입니다.".encode('utf-8')
print(f"\n원본 메시지: {message.decode('utf-8')}")
# 3. 메시지 암호화
# encrypt() 메서드는 메시지를 안전하게 암호화하고, IV, 타임스탬프, HMAC 등을 포함합니다.
encrypted_message = f.encrypt(message)
print(f"암호화된 메시지: {encrypted_message}")
# 4. 암호화된 메시지 복호화
# decrypt() 메서드는 암호문을 복호화하고, HMAC을 검증하여 메시지 변조 여부를 확인합니다.
# 만약 키가 다르거나 메시지가 변조되었다면 InvalidToken 오류가 발생합니다.
try:
    decrypted_message = f.decrypt(encrypted_message)
    print(f"복호화된 메시지: {decrypted_message.decode('utf-8')}")
except Exception as e:
    print(f"복호화 중 오류 발생: {e}")
# --- 키가 다를 경우 오류 예시 ---
print("\n--- 키가 다를 경우 오류 예시 ---")
wrong_key = Fernet.generate_key() # 잘못된 키 생성
f_wrong = Fernet(wrong_key)
try:
    f_wrong.decrypt(encrypted_message)
except Exception as e:
    print(f"잘못된 키로 복호화 시도 시 오류: {e}")
# --- 메시지가 변조될 경우 오류 예시 ---
print("\n--- 메시지 변조될 경우 오류 예시 ---")
mangled_message = encrypted_message[:-5] + b'abcde' # 암호문 일부 변조
try:
    f.decrypt(mangled_message)
except Exception as e:
    print(f"변조된 메시지 복호화 시도 시 오류: {e}")