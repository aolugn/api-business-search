import requests


# API 1: get country name and capital
def get_country_data(country_name):
    url = f"https://restcountries.com/v3.1/name/{country_name}"
    response = requests.get(url, timeout=10)

    if response.status_code != 200:
        print("REST Countries request failed")
        print(response.status_code)
        return None, None

    countries = response.json()

    if not countries:
        print("No country found with the given name")
        return None, None

    country = countries[0]
    name = country["name"]["common"]

    if "capital" not in country or not country["capital"]:
        print("No capital found for the country")
        return None, None

    capital = country["capital"][0]
    return name, capital


# API 2: get businesses from RapidAPI
def get_businesses(capital, category, headers, limit):
    url = "https://local-business-search.p.rapidapi.com/search"

# query parameters for API request
    params = {
        "query": f"{category} in {capital}",
        "limit": limit,
    }

    response = requests.get(url, headers=headers, params=params, timeout=10)

    if response.status_code != 200:
        print("RapidAPI request failed")
        print(response.status_code)
        return []

    result = response.json()

    if "data" not in result or not result["data"]:
        print("No businesses found for the given category and capital")
        return []

    return result["data"]
