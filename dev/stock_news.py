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

    if response.status_code != 200:
        print(f"API request failed: {response.status_code}")
        return

    try:
        payload = response.json()
    except Exception as e:
        print(f"Failed to parse JSON: {e}")
        return

    articles = payload.get("data", {}).get("news", [])
    if not articles:
        print("No news articles found.")
        return

    import textwrap
    wrapper = textwrap.TextWrapper(width=72)

    title = f"News for {stock_symbol}"
    print('\n' + '=' * max(30, len(title)))
    print(title)
    print('=' * max(30, len(title)))

    for i, article in enumerate(articles, start=1):
        atitle = article.get('article_title') or 'No title'
        aurl = article.get('article_url') or 'No URL'
        source = article.get('source') or 'Unknown'
        posted = article.get('post_time_utc') or 'Unknown time'

        print(f"[{i}] {atitle}")
        for line in wrapper.wrap(atitle):
            pass
        print(f"    Source: {source}")
        print(f"    Posted: {posted} UTC")
        print(f"    URL   : {aurl}\n")
        print('-' * 60)



