text = input("enter a message: ")
shift = int(input("enter the key: "))

result = ""

for char in text:
    if char.isalpha():
        new_code = ord(char) + shift
        result = result + chr(new_code)
    else:
        result = result + char
print ('result:', result)

# что то получилось, но все еще не сам пишу 24.11.2026, это шифр цезаря