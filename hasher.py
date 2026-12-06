import hashlib

text = input('введи пароль или текст для хеширования: ')

hash_object = hashlib.sha256(text.encode())
hex_hash = hash_object.hexdigest()

print("твой  SHA-256 отпечаток: ")
print(hex_hash) 