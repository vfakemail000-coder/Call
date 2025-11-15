import requests

num = 9100191001

url = f"https://api.eyecon-app.com/app/getnames.jsp?cli=91{num}&lang=en&is_callerid=true&is_ic=true"
headers = {
  "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/87.0.4280.88 Safari/537.36",
  "accept": "application/json",
  "e-auth-v": "e1",
  "e-auth": "dc68f635-ebf4-4201-b713-6d1748fa6c19",
  "e-auth-c": "48",
  "e-auth-k": "PgdtSBeR0MumR7fO",
  "accept-charset": "UTF-8",
  "content-type": "application/x-www-form-urlencoded; charset=utf-8",
  "Host": "api.eyecon-app.com",
  "Connection": "Keep-Alive",
  "Accept-Encoding": "gzip"
}

res = requests.get(url, headers=headers)
print(res.json())
