import requests

url = input('paste your url: ')

try:
    response = requests.get(url, timeout=3)
    print("status-code:", response.status_code)
    
    if response.status_code == 200:
        print("site is working!")
    elif response.status_code == 404:
        print ("site not found, sorry")
    else:
        print("site isn't working:")
except requests.exceptions.RequestException:
    print("failed to connect, check your url and internet")        
    
    
    # print("site isn't working:")
    # это просто пометка, я уже чувствую себя мистером роботом и крутым антихакером XD
    # кстати, как забиндить клавишу на очистку терминала или какая комбинация уже есть? 