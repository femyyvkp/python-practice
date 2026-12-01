import urllib.request
import json

print("===== CURRENCY CONVERTER =====")

try:
    url = "https://open.er-api.com/v6/latest/USD"

    response = urllib.request.urlopen(url, timeout=10)
    data = json.loads(response.read().decode())

    if data["result"] != "success":
        print("Unable to get exchange rates.")
    else:
        rates = data["rates"]

        amount = float(input("Enter amount in USD: "))
        currency = input("Convert to currency (INR, EUR, GBP): ").upper()

        if currency in rates:
            converted = amount * rates[currency]

            print("\n===== CONVERSION RESULT =====")
            print("USD:", amount)
            print(currency + ":", round(converted, 2))
        else:
            print("Currency not supported.")

except Exception as error:
    print("Could not connect to the exchange-rate API.")
    print("Please check your internet connection.")
    
print("==============================")