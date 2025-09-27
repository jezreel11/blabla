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

    if response.status_code != 200:
        print(f"API request failed: {response.status_code}")
        return

    try:
        payload = response.json()
    except Exception as e:
        print(f"Failed to parse response JSON: {e}")
        return

    data = payload.get("data", {})

    # Safely extract fields
    company_name = data.get("name") or "N/A"
    symbol = data.get("symbol") or stock_symbol
    price = data.get("price")
    high = data.get("high")
    low = data.get("low")
    change_percent = data.get("change_percent")
    previous_close = data.get("previous_close") or data.get("prev_close")
    open_price = data.get("open")
    volume = data.get("volume")
    last_updated = data.get("last_update_utc") or "N/A"

    # Formatters
    def fmt_price(x):
        try:
            return f"${float(x):,.2f}"
        except Exception:
            return "N/A"

    def fmt_percent(x):
        try:
            return f"{float(x):+.2f}%"
        except Exception:
            return "N/A"

    def fmt_int(x):
        try:
            return f"{int(x):,}"
        except Exception:
            return "N/A"

    # Build pretty output
    header = f"{company_name} ({symbol})"
    print('\n' + '=' * max(30, len(header)))
    print(header)
    print('=' * max(30, len(header)))

    left_width = 18
    print(f"{'Current Price:'.ljust(left_width)} {fmt_price(price)}")
    print(f"{'Change %:'.ljust(left_width)} {fmt_percent(change_percent)}")
    print(f"{'Previous Close:'.ljust(left_width)} {fmt_price(previous_close)}")
    print(f"{'Open:'.ljust(left_width)} {fmt_price(open_price)}")
    print(f"{'Day High:'.ljust(left_width)} {fmt_price(high)}")
    print(f"{'Day Low:'.ljust(left_width)} {fmt_price(low)}")
    print(f"{'Volume:'.ljust(left_width)} {fmt_int(volume)}")
    print(f"{'Last Updated:'.ljust(left_width)} {last_updated}")
    print('=' * max(30, len(header)) + '\n')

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




