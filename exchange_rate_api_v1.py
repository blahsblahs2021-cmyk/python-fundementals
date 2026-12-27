import requests

response = requests.get("https://open.er-api.com/v6/latest/USD")
if response.status_code == 200:
    data = response.json()
else:
    print("Error", response.status_code)


def convert(amount, currency):
    return amount * data['rates'][currency]
    
#usd_tnd_rate = data['rates']['TND'] 
#print(f"1 USD = {usd_tnd_rate} TND")
#print(f"1 USD = {data['rates']['EUR']} EUR")
#print(f"1 USD = {data['rates']['GBP']} GBP")

try:
    #amount = float(input("Convert Money from USD to TND: "))
    #print(f"{amount} USD = {amount * usd_tnd_rate} TND")

    amount = float(input('Enter amount USD: '))
    currency = input('choose currency (TND, EUR, GBP): ').upper()
    if currency in data['rates']:
        converted_amount = convert(amount, currency)
        print(f"{amount} USD = {converted_amount} {currency}")
    else:
        print('invalid currency')
except ValueError:
    print('Invalid Value')

def convert(amount, currency):
    return amount * data['rates'][currency]


