import requests
import json
from dotenv import load_dotenv
import os
load_dotenv()
api_key = os.getenv('API_KEY')

def company_overview(stock_symbol):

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

    # Safe extracts with defaults
    company_name = data.get("name") or stock_symbol
    company_type = data.get("type") or "N/A"
    about = data.get("about") or "No description available."
    last_updated = data.get("last_update_utc") or "N/A"
    website = data.get("company_website") or "N/A"
    country = data.get("company_country") or "N/A"
    state = data.get("company_state") or "N/A"
    ceo = data.get("company_ceo") or "N/A"
    employees = data.get("company_employees") or "N/A"
    founded = data.get("company_founded_date") or "N/A"

    # Nicely print with wrapping for the about text
    import textwrap
    wrapper = textwrap.TextWrapper(width=78)

    header = f"{company_name} — Company Overview"
    print('\n' + '=' * max(30, len(header)))
    print(header)
    print('=' * max(30, len(header)))

    left_width = 20
    print(f"{'Type:'.ljust(left_width)} {company_type}")
    print(f"{'Website:'.ljust(left_width)} {website}")
    print(f"{'Country / State:'.ljust(left_width)} {country} / {state}")
    print(f"{'CEO:'.ljust(left_width)} {ceo}")
    print(f"{'Employees:'.ljust(left_width)} {employees}")
    print(f"{'Founded:'.ljust(left_width)} {founded}")
    print(f"{'Last Updated:'.ljust(left_width)} {last_updated}\n")

    print('About:')
    for line in wrapper.wrap(about):
        print('  ' + line)

    print('\n' + '=' * max(30, len(header)) + '\n')

