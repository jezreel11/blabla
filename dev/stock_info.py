import requests
import json
from dotenv import load_dotenv
import os
load_dotenv()
api_key = os.getenv('API_KEY')

def display_stock_info(stock_symbol):

    url = "https://real-time-finance-data.p.rapidapi.com/stock-overview"
    querystring = {"symbol": f"{stock_symbol}:NASDAQ", "language": "en"}

    headers = {
	"x-rapidapi-key": f"{api_key}",
	"x-rapidapi-host": "real-time-finance-data.p.rapidapi.com"
}

    response = requests.get(url, headers=headers, params=querystring)

    if response.status_code == 200:
        data = response.json() 

        company_name  =     (data["data"]["name"])
        current_price =     (data["data"]["price"])
        high          =     (data["data"]["high"])
        low           =     (data["data"]["low"])
        last_updated  =     (data["data"]["last_update_utc"])

        print("\n--"*10, "Stock Info","--"*10)
        print(f"Company Name: {company_name}\n")
        print(f"Current Price: {current_price}\n")
        print(f"High: {high}\n")
        print(f"Low: {low}\n")
        print(f"Last Updated: {last_updated}")
        print("-"*40 + "\n")

    else:
        print(response.status_code)

def compare_stocks(stock_symbol, stock_symbol2):
    """Fetch overview for two symbols and compare their change_percent values.

    Returns a human-readable string describing which stock performed better or
    an error message if data can't be retrieved/parsed.
    """
    def fetch_overview(sym):
        url = "https://real-time-finance-data.p.rapidapi.com/stock-overview"
        querystring = {"symbol": f"{sym}:NASDAQ", "language": "en"}
        headers = {
            "x-rapidapi-key": f"{api_key}",
            "x-rapidapi-host": "real-time-finance-data.p.rapidapi.com"
        }
        resp = requests.get(url, headers=headers, params=querystring)
        if resp.status_code != 200:
            raise RuntimeError(f"API request failed for {sym}: {resp.status_code}")
        return resp.json().get("data", {})

    try:
        data1 = fetch_overview(stock_symbol)
        data2 = fetch_overview(stock_symbol2)
    except Exception as e:
        print(f"Error fetching data: {e}")
        return None

    # Extract change_percent and symbol/name
    def parse_change(d):
        # change_percent might be a string like "1.23" or a number; handle both
        cp = d.get("change_percent")
        try:
            return float(cp)
        except (TypeError, ValueError):
            return None

    cp1 = parse_change(data1)
    cp2 = parse_change(data2)

    name1 = data1.get("name") or stock_symbol
    name2 = data2.get("name") or stock_symbol2

    if cp1 is None or cp2 is None:
        print(f"Could not parse change_percent for {stock_symbol if cp1 is None else stock_symbol2}.")
        return None

    # Compare and return a formatted result
    if cp1 > cp2:
        return f"{name1} ({stock_symbol}) performed better than {name2} ({stock_symbol2}) with a {cp1:.2f}% vs {cp2:.2f}% change."
    elif cp1 < cp2:
        return f"{name2} ({stock_symbol2}) performed better than {name1} ({stock_symbol}) with a {cp2:.2f}% vs {cp1:.2f}% change."
    else:
        return f"Both {name1} ({stock_symbol}) and {name2} ({stock_symbol2}) had the same performance ({cp1:.2f}%)."




'''def compare_stocks(stock_symbol, stock_symbol2):
    while True:
        decision = input("\nWould You like to compare with another stock? (y/n) ").strip().lower()
        if decision == 'y':
            while True:
                stock_symbol2 = input("\nEnter the second stock symbol (e.g. MSFT): ").strip().upper()
                if stock_symbol2:
                    print(f"\nComparing {stock_symbol} with {stock_symbol2}...\n")
                    if stock_symbol["change_percent"] > stock_symbol2["change_percent"]:
                        return f"{stock_symbol['symbol']} performed better than {stock_symbol2['symbol']} with a {stock_symbol['change_percent']:.2f}% gain."
                    elif stock_symbol["change_percent"] < stock_symbol2["change_percent"]:
                        return f"{stock_symbol2['symbol']} performed better than {stock_symbol['symbol']} with a {stock_symbol2['change_percent']:.2f}% gain."
                    else:
                        return f"Both {stock_symbol['symbol']} and {stock_symbol2['symbol']} had the same performance ({stock_symbol['change_percent']:.2f}%)."
                print("Invalid input. Please enter a valid stock symbol.")
        else:
            print("Exiting comparison.\n")
            break
'''