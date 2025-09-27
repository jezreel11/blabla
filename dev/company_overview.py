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

    if response.status_code == 200:
        data = response.json()
        print(json.dumps(data, indent=4))  

        
        company_name            =     (data["data"]["name"])
        type                    =     (data["data"]["type"])
        about                   =     (data["data"]["about"])
        last_updated            =     (data["data"]["last_update_utc"])
        company_website         =     (data["data"]["company_website"])
        company_country         =     (data["data"]["company_country"])
        company_state           =     (data["data"]["company_state"])
        company_ceo             =     (data["data"]["company_ceo"])
        company_employees       =     (data["data"]["company_employees"])
        company_founded_date    =     (data["data"]["company_founded_date"])

        print("\n--"*10, "Company Overview","--"*10) 
        print(f"Company Name: {company_name}\n")
        print(f"Type: {type}\n")
        print(f"About:\n{about}\n")
        print(f"Company Website: {company_website}\n")
        print(f"Company Country: {company_country}\n")
        print(f"Company State: {company_state}\n")
        print(f"Company CEO: {company_ceo}\n")
        print(f"Company Employees: {company_employees}\n")
        print(f"Company Founded Date: {company_founded_date}\n")
        print(f"Last Updated: {last_updated}\n")
        print("--"*40 + "\n")

    else:
        print(response.status_code)

