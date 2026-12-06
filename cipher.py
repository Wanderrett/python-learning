text = input("enter a message: ")
shift = int(input("enter the key: "))

result = ""

for char in text:
    if 'a' <= char <= 'z':
        result = result + chr((ord(char) - ord('a') + shift) % 26 + ord('a'))
    elif 'A' <= char <= 'Z':
        result = result + chr((ord(char) - ord('A') + shift) % 26 + ord('A'))
    elif 'а' <= char <= 'я':
        result = result + chr((ord(char) - ord('а') + shift) % 32 + ord('а'))
    elif 'А' <= char <= 'Я':
        result = result + chr((ord(char) - ord('А') + shift) % 32 + ord('А'))
    else:
        result = result + char

print('result:', result)