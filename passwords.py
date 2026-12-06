import random
import string

while True:
    try:
        length = int(input("какой длины нужен пароль? введи число: "))  
        break
    except ValueError:
        print("Ошибка! Введи именно число.")       
characters = string.ascii_letters + string.digits + "!@#$%^&*"

for i in range(5):
    password = "".join(random.choice(characters) for _ in range(length))
    print ("твой надежный пароль: ", password )   