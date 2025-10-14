import bcrypt

#1.사용자 등록
password = b"dbxorkd"
hashed_password = bcrypt.hashpw(password, bcrypt.gensalt())
print("password:", password)
print("Hashed password:", hashed_password)

#2.로그인
password = b"dbxorkd"
if bcrypt.checkpw(password, hashed_password):
  print("로그인 성공")
else:
  print("로그인 실패")



