import random
import sys
# 1. RSA 핵심 수학 연산 구현
def gcd(a, b):
    """최대공약수 (유클리드 호제법)"""
    while b:
        a, b = b, a % b
    return a
def extended_gcd(a, b):
    """확장 유클리드 호제법: ax + by = gcd(a, b)를 만족하는 (gcd, x, y)를 반환"""
    if a == 0:
        return b, 0, 1
    g, x1, y1 = extended_gcd(b % a, a)
    x = y1 - (b // a) * x1
    y = x1
    return g, x, y
def mod_inverse(a, m):
    """모듈러 역원: a * x ≡ 1 (mod m)를 만족하는 x를 반환"""
    g, x, y = extended_gcd(a, m)
    if g != 1:
        raise Exception('모듈러 역원이 존재하지 않습니다.')
    return x % m
def power_mod(base, exp, mod):
    """모듈러 거듭제곱: (base ** exp) % mod를 효율적으로 계산"""
    res = 1
    base %= mod
    while exp > 0:
        if exp % 2 == 1:
            res = (res * base) % mod
        base = (base * base) % mod
        exp //= 2
    return res
def is_prime(n):
    """소수 판별 (간단한 테스트)"""
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True
def generate_random_prime(bits=16):
    """bits 비트 길이의 임의 소수 생성 (교육용).
    실제 보안용으로는 Miller-Rabin 및 큰 비트수(예: 2048) 사용 권장."""
    if bits < 2:
        raise ValueError("bits는 최소 2 이상이어야 합니다.")
    attempt = 0
    while True:
        attempt += 1
        # 최상위 비트를 1로 설정하여 정확한 비트 길이를 보장, 홀수로 강제
        candidate = random.getrandbits(bits) | (1 << (bits - 1)) | 1
        if is_prime(candidate):
            # 간단한 로그
            print(f"생성된 소수 (bits={bits}, 시도={attempt}): {candidate}")
            return candidate
# 2. 키 생성 함수
def generate_keys(p_val, q_val):
    """RSA 키 쌍 (공개키, 개인키) 생성"""
    print("--- 1. 키 생성 단계 ---")
    p = p_val
    q = q_val
    if not (is_prime(p) and is_prime(q) and p != q):
        raise ValueError("p와 q는 서로 다른 소수여야 합니다.")
    n = p * q
    print(f"1) 두 소수 P={p}, Q={q} 선택")
    print(f"2) 모듈러스 N = P * Q = {n}")
    phi_n = (p - 1) * (q - 1)
    print(f"3) 오일러 피 함수 Φ(N) = (P-1)*(Q-1) = {phi_n}")
    e = 65537
    while gcd(e, phi_n) != 1:
        e = random.randrange(2, phi_n)
    print(f"4) 공개 지수 E={e} 선택 (단, gcd(E, Φ(N))=1)")
    d = mod_inverse(e, phi_n)
    print(f"5) 개인 지수 D 계산 (E*D ≡ 1 mod Φ(N)): D = {d}")
    public_key = (e, n)
    private_key = (d, n)
    print(f"\n✅ 공개키 (E, N): {public_key}")
    print(f"✅ 개인키 (D, N): {private_key}")
    return public_key, private_key, n
# 3. 암호화 함수
def encrypt(public_key, plaintext):
    """RSA 암호화: Ciphertext = Plaintext^e mod n"""
    e, n = public_key
    print("\n--- 2. 암호화 단계 ---")
    print(f"평문(M): {plaintext}")
    print(f"공개키 (E, N): ({e}, {n})")
    ciphertext = power_mod(plaintext, e, n)
    print(f"암호화 연산: C = M^E mod N = {plaintext}^{e} mod {n}")
    print(f"✅ 암호문(C): {ciphertext}")
    return ciphertext
# 4. 복호화 함수
def decrypt(private_key, ciphertext):
    """RSA 복호화: Plaintext = Ciphertext^d mod n"""
    d, n = private_key
    print("\n--- 3. 복호화 단계 ---")
    print(f"암호문(C): {ciphertext}")
    print(f"개인키 (D, N): ({d}, {n})")
    plaintext = power_mod(ciphertext, d, n)
    print(f"복호화 연산: M = C^D mod N = {ciphertext}^{d} mod {n}")
    print(f"✅ 복호화된 평문(M): {plaintext}")
    return plaintext
# 5. 시뮬레이션 실행
def rsa_simulation(p_val, q_val, message):
    """RSA 전체 과정 시뮬레이션"""
    try:
        public_key, private_key, n = generate_keys(p_val, q_val)
        if message >= n:
            print(f"\n⚠️ 경고: 메시지 {message}가 모듈러스 N={n}보다 크므로, RSA 시연을 위해 메시지 값을 N보다 작게 조정합니다.")
            message = message % n
        ciphertext = encrypt(public_key, message)
        decrypted_message = decrypt(private_key, ciphertext)
        print("\n--- 4. 최종 결과 ---")
        print(f"최초 평문: {message}")
        print(f"복호화된 평문: {decrypted_message}")
        print(f"일치 여부: {message == decrypted_message}")
    except Exception as e:
        print(f"\n❌ 오류 발생: {e}")
if __name__ == "__main__":
    # 커맨드라인 인수로 bits 받기 (예: python rsa-simulation-1.py 16)
    bits = None
    if len(sys.argv) > 1:
        try:
            bits = int(sys.argv[1])
        except ValueError:
            print("커맨드라인 인수 bits는 정수여야 합니다. 입력 무시하고 프롬프트로 진행합니다.")
    # 커맨드라인에 없으면 입력 프롬프트 사용
    if bits is None:
        user = input("소수 비트 길이(bits)를 입력하세요 (예: 16). 기본값 16: ").strip()
        if user == "":
            bits = 16
        else:
            try:
                bits = int(user)
            except ValueError:
                print("잘못된 입력, 기본값 16 사용.")
                bits = 16
    # 안전장치: 너무 큰 값은 실행 시간 증가
    if bits > 2048:
        print("경고: 매우 큰 비트 값은 시간이 오래 걸립니다. 2048 이하로 설정합니다.")
        bits = 2048
    print(f"요청된 비트 길이: {bits}")
    # 소수 생성
    p = generate_random_prime(bits)
    q = generate_random_prime(bits)
    while q == p:
        q = generate_random_prime(bits)
    # 예시 메시지 (필요시 변경 가능)
    MESSAGE_EXAMPLE = 10101
    rsa_simulation(p, q, MESSAGE_EXAMPLE)