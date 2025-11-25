from  Crypto.PublicKey  import  RSA
from  Crypto.Random import get_random_bytes
from  Crypto.Cipher import AES, PKCS1_OAEP

#RSA암호화:공개키이용한암호화
data="ImetaliensinUFO.Hereisthemap.내가ET를만났다구.".encode("utf-8")
file_out=open("encrypted_data.bin","wb")

recipient_key=RSA.import_key(open("publicKey.pem").read())
session_key=get_random_bytes(16)   #AES암호화를위한난수키생성

#Encrypt the session key with the public RSAkey
cipher_rsa=PKCS1_OAEP.new(recipient_key)
enc_session_key=cipher_rsa.encrypt(session_key)

#Encrypt the data with the AES sessionkey
cipher_aes=AES.new(session_key,AES.MODE_EAX)
ciphertext,tag=cipher_aes.encrypt_and_digest(data)
[file_out.write(x) for x in(enc_session_key,cipher_aes.nonce,tag,ciphertext)]
file_out.close()

# RSA 복호화 : 개인키를 이용한 복호화
file_in = open("encrypted_data.bin", "rb")
private_key = RSA.import_key(open("privateKey.pem").read())
enc_session_key, nonce, tag, ciphertext = \
[file_in.read(x) for x in (private_key.size_in_bytes(), 16, 16, -1)]

# Decrypt the session key with the private RSA key
cipher_rsa = PKCS1_OAEP.new(private_key)
session_key = cipher_rsa.decrypt(enc_session_key)

# Decrypt the data with the AES session key
cipher_aes = AES.new(session_key, AES.MODE_EAX, nonce)
data = cipher_aes.decrypt_and_verify(ciphertext, tag)
print(data.decode("utf-8"))


# RSA 복호화 : 개인키를 이용한 복호화
file_in = open("encrypted_data.bin", "rb")
private_key = RSA.import_key(open("privateKey.pem").read())
enc_session_key, nonce, tag, ciphertext = \
[file_in.read(x) for x in (private_key.size_in_bytes(), 16, 16, -1)]

# Decrypt the session key with the private RSA key
cipher_rsa = PKCS1_OAEP.new(private_key)
session_key = cipher_rsa.decrypt(enc_session_key)

# Decrypt the data with the AES session key
cipher_aes = AES.new(session_key, AES.MODE_EAX, nonce)
data = cipher_aes.decrypt_and_verify(ciphertext, tag)
print(data.decode("utf-8"))

