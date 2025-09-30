from Crypto.Hash import SHA256 # PyCryptodome 라이브러리에서 SHA256 해시 모듈을 불러옴

hash_object = SHA256.new(data=b'First') # "First(입력할 평문)"라는 바이트 데이터를 입력으로 받아 새로운 SHA-256 해시 객체 생성
# 초기 데이터("First")가 이미 해시 객체에 포함됨

hash_object.update(b'Second')  # 추가 데이터 "Second"를 해시 계산에 반영
# 즉, 현재까지 입력된 데이터 = "FirstSecond"

hash_object.update(b'Third')  # 추가 데이터 "Third"를 해시 계산에 반영
# 즉, 최종 입력 데이터 = "FirstSecondThird"

print(hash_object.digest()) # 해시 결과를 '바이너리(byte)' 형태로 출력 (사람이 읽기 어려움, 32바이트 길이)

print(hash_object.hexdigest()) # 해시 결과를 '16진수 문자열(hex)' 형태로 출력 (사람이 읽기 편리함, 64자리 문자열)

# 대칭키 암호와 다르게 입력값에 따라 똑같은결과가 나옴(헤시함수 때문). '해시 함수는 입력값이 같으면 항상 같은 출력이 나오며, 대칭키 암호처럼 키에 따라 결과가 달라지지 않는다.' 

# 대칭키 암호는 **키 + 입력(평문)**이 필요해서, 같은 입력이라도 키에 따라 결과가 달라집니다.