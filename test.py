from cryptography.fernet import Fernet   # cryptography 패키지의 Fernet 클래스를 불러옴 (대칭키 암호화를 쉽게 사용할 수 있는 도구)

# Put this somewhere safe!              # (주의 문구) 생성한 키는 안전하게 보관해야 함. 잃어버리면 복호화 불가, 노출되면 누구나 복호화 가능

key = Fernet.generate_key()              # 암호화/복호화에 사용할 '대칭키' 생성 (랜덤하게 만들어짐, 32바이트)
f = Fernet(key)                          # 생성된 키로 Fernet 객체 생성 (이 객체를 통해 암호화/복호화 수행)

token = f.encrypt(b"secret message hello nice to meet you.")  
# 문자열(바이트 형식)을 암호화 → 암호문(token) 생성
# 주의: f.encrypt()는 바이트(b"...") 타입만 입력 가능
# 결과는 안전하게 저장/전송할 수 있는 암호문(토큰)

print(token)    # 암호문 출력 (사람이읽을 수 없는 긴 문자열 형태)
print(f.decrypt(token)) # 암호문을 다시 복호화 → 원래 평문 메시지 출력
