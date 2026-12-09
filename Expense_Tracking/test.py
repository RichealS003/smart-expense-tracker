import requests
# response = requests.get("https://api.frankfurter.dev/v2/rate/usd/eur")
# print(response.json())
# print("Requests successfully installed.")
# data = response.json()
# print(data["date"])
# original_amount = 6000
# converted_amount = original_amount * data["rate"]
# print(converted_amount)
original_amount = int(input("Enter the amount you want to convert"))
old_currency = input("Enter the currency you want to covert from").strip().lower()
new_currency = input("Enter the currency you want to convert to").strip().lower()
response = requests.get(f"https://api.frankfurter.dev/v2/rate/{old_currency}/{new_currency}")
data = response.json()
converted_amount = original_amount * data["rate"]
print(converted_amount)