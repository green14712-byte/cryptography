import os
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

key = os.urandom(32) #16>128-bit, 24>192-bit, 32>256-bit
iv = os.urandom(16) #128-bit Block Size

cipher = Cipher(algorithms.AES(key), modes.CTR(iv))
encryptor = cipher.encryptor()
ct = encryptor.update(b"a secret meesage") + encryptor.finalize()

#송신자 -> 수신자: <ct, iv> 전송

#수신자 복호화
cipher1 = Cipher(algorithms.AES(key), modes.CTR(iv))
decryptor = cipher1.decryptor()
recoveredtext = decryptor.update(ct) + decryptor.finalize()

print(recoveredtext)
