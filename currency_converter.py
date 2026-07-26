import requests
print("_____Currency Converter_____")

from_curr=input("Enter the currency from : ").upper()
to_curr=input("Enter the currency to : ").upper()
Amount=int(input("Enter the amount : "))
if Amount <= 0:
    print("Amount must be greater than 0.")
else:
    url=f"https://api.exchangerate-api.com/v4/latest/{from_curr}"
    response=requests.get(url)
    data=response.json()
    try:
        rate=data["rates"][to_curr]
        converted_amount=Amount*rate
        print(f"{Amount} {from_curr} = {converted_amount:.2f}{to_curr}")
    except KeyError:
        print("Invalid currency code .")
