import requests
import json
from dotenv import load_dotenv
import os
load_dotenv()
api_key = os.getenv('API_KEY')
def stock_news(stock_symbol):

    url = "https://real-time-finance-data.p.rapidapi.com/stock-news"

    querystring = {"symbol":f"{stock_symbol}:NASDAQ","language":"en"}

    headers = {
	"x-rapidapi-key": f"{api_key}",
	"x-rapidapi-host": "real-time-finance-data.p.rapidapi.com"
}

    response = requests.get(url, headers=headers, params=querystring)
    data = response.json()
    if response.status_code == 200:
        news_list = data["data"]["news"]
        for i in news_list: 
            print(i)
            print("--"*20)
        
    else:
        print(response.status_code)

if __name__ == "__main__":
    stock_news()