import requests
import json
from dotenv import load_dotenv
import os
load_dotenv()
api_key = os.getenv('API_KEY')

def stock_info(stock_symbol):

    url = "https://real-time-finance-data.p.rapidapi.com/stock-overview"
    querystring = {"symbol": f"{stock_symbol}:NASDAQ", "language": "en"}

    headers = {
	"x-rapidapi-key": f"{api_key}",
	"x-rapidapi-host": "real-time-finance-data.p.rapidapi.com"
}

    response = requests.get(url, headers=headers, params=querystring)

    if response.status_code == 200:
        data = response.json()
        print(json.dumps(data, indent=4))  

        
        company_name  =     (data["data"]["name"])
        current_price =     (data["data"]["price"])
        high          =     (data["data"]["high"])
        low           =     (data["data"]["low"])
        last_updated  =     (data["data"]["last_update_utc"])
    else:
        print(response.status_code)


if __name__ == "__main__":
    stock_symbol = input("Enter stock symbol... ").upper()
    stock_info(stock_symbol)