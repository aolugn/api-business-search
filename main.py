import os
from api import get_country_data, get_businesses
from database import setup_db, save_country, save_business
from report import create_html


country_name = "united kingdom"   # input: country
category = "tech companies"       # input: business type
limit = 10                        # number of results

# get API key
api_key = os.getenv("RAPIDAPI_KEY")

# exit if missing API key
if not api_key:
    print("Missing RAPIDAPI_KEY")
    exit()

headers = {
    "X-RapidAPI-Key": api_key,
    "X-RapidAPI-Host": "local-business-search.p.rapidapi.com",
}

# connect database
conn, cursor = setup_db()

# API 1: country + capital
name, capital = get_country_data(country_name)

# exit if API 1 failed
if not name or not capital:
    conn.close()
    exit()

# save country
country_id = save_country(cursor, conn, name, capital)

# get businesses from API 2 using capital from API 1
businesses = get_businesses(capital, category, headers, limit)

# exit if no results
if not businesses:
    conn.close()
    exit()

print(f"Country: {name}")
print(f"Capital: {capital}")
print(f"\nResults for {category} in {capital}:\n")

html_items = []  # list to build HTML output

# loop + print + save
for i, business in enumerate(businesses, start=1):
    business_name = business.get("name", "N/A")
    print(f"{i}. {business_name}")

    html_items.append(f"<li>{business_name}</li>")
    save_business(cursor, country_id, business_name)

# commit changes
conn.commit()

# create HTML report
create_html(name, capital, category, html_items)
report_path = "file://" + os.path.abspath("report.html")
print(f"\nCreated report: {report_path}")
conn.close()
