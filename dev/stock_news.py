import requests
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
        print("\n-"*20, "Stock News","-"*20)
        for i, article in enumerate(data["data"]["news"], start=1):
            
            print(f"Article {i}\n")
            print(f"Title       : {article['article_title']}\n")
            print(f"URL         : {article['article_url']}\n")
            print(f"Source      : {article['source']}\n")
            print(f"Time Posted (UTC) : {article['post_time_utc']}")
            print("-"*40 + "\n")
                
    else:
        print(response.status_code)


