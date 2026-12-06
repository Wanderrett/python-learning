import requests

sites = ["https://google.com", "https://github.com", "https://github.com/abracadabra123"]

for url in sites:
    print("check:", url)
    try:
        response = requests.get(url, timeout=3)
        print("status-code:", response.status_code)

        if response.status_code == 200:
            print("site is working!")
        elif response.status_code == 404:
            print("site not found, sorry")
        else:
            print("site isn't working:")
    except requests.exceptions.RequestException:
        print("failed to connect, check your url and internet")