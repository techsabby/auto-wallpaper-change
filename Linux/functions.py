import subprocess
import requests
import datetime
from pathlib import Path

latitude = "40.712784"
longitude = "-74.005943"

api_url = "https://api.sunrise-sunset.org/json?lat=" + latitude + "&lng=" + longitude + "&tzid=America/New_York" + "&date=" 

def get_twilight_api(date):
    response = requests.get(api_url + str(date))
    api_json = response.json()
    api_data = api_json.get("results")
    
    return api_data

# * api_data = json and date = datetime object 
def get_sunrise_datetime(api_data, date):
	sunrise = api_data['sunrise']

	if (sunrise[1] == ":"):
		sunrise = "0" + sunrise

	sunrise_hour = int(sunrise[0] + sunrise[1]) 
	sunrise_minute = int(sunrise[3] + sunrise[4])
	sunrise_date_time_EST = datetime.datetime(date.year, date.month, date.day, sunrise_hour, sunrise_minute)

	return sunrise_date_time_EST

def get_sunset_datetime(api_data, date):
	sunset = api_data['sunset']

	if (sunset[1] == ':'):
		sunset = "0" + sunset

	sunset_hour = int(sunset[0] + sunset[1]) 
	sunset_hour = sunset_hour + 12 # set hour to be in 24 hour format 
	sunset_minute = int(sunset[3] + sunset[4])
	sunset_date_time_EST = datetime.datetime(date.year, date.month, date.day, sunset_hour, sunset_minute)

	return sunset_date_time_EST

def set_wallpaper(wallpaper_name):
	wallpaper_path = Path("~/.local/share/auto-wallpaper/" + wallpaper_name).expanduser()
	wallpaper_uri = wallpaper_path.as_uri()
	print(wallpaper_uri)
	subprocess.run(["gsettings", "set", "org.cinnamon.desktop.background", "picture-uri", wallpaper_uri], check = True)