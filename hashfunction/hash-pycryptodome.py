from Crypto.Hash import SHA256, SHA384, SHA512
from cryptography.hazmat.primitives import hashes

meesage1 = "Hash test. 한글 메세지. ヘッシュメッセージ."
msg1 = meesage1.encode("utf-8")
print("Message:", meesage1)

h = SHA256.new()
h.update(msg1)
print("SHA256 hash:", h.hexdigest())

h = SHA384.new()
h.update(msg1)
print("SHA384 hash:", h.hexdigest())

h = SHA512.new()
h.update(msg1)
print("SHA512 hash:", h.hexdigest())




digist = hashes.Hash(hashes.SHA256())
digist.update(msg1)
hash_value = digist.finalize()
print("SHA256 hash:", hash_value.hex())

digist = hashes.Hash(hashes.SHA384())
digist.update(msg1)
hash_value = digist.finalize()
print("SHA384 hash:", hash_value.hex())

digist = hashes.Hash(hashes.SHA512())
digist.update(msg1)
hash_value = digist.finalize()
print("SHA512 hash:", hash_value.hex())
