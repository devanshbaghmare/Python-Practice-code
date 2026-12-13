import requests
url = "https://api.exchangerate-api.com/v4/latest/USD"

response = requests.get(url)

print(response.status_code)
data=response.json()
print(data['base'])
print(data['rates']['INR'])