import hashlib

password = input("придумай пароль: ")
saved_hash = hashlib.sha256(password.encode()).hexdigest()
print('аккаунт создан! в базе сохранен хеш:', saved_hash)
print('-' * 40)

login_password = input('введи пароль: ')
login_hash = hashlib.sha256(login_password.encode()).hexdigest()

if login_hash == saved_hash:
    print("доступ разрешен, пароль верный")
else:
    print ('неверный пароль, доступ запрещен')