import requests
import os

api_key = os.environ.get("WEATHER_API_KEY")
api_url_base = "https://api.weatherapi.com/v1/"
api_url_json = "current.json?"
api_key = "key=" + api_key
api_location = "&q=New_York"
full_url = api_url_base + api_url_json + api_key + api_location


def get_condition():
    print(full_url)
    response = requests.get(full_url)
    api_json = response.json()
    data = api_json['current']
    data_extracted = data['condition']
    print(data_extracted)
    code = data_extracted['code']
    
    return code 