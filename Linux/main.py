import datetime
import functions
import time
import weather
import os

day_wallpaper = "TtCSAWE.jpeg"
night_wallpaper = "wallhaven-9dqwqk.jpg"

while True:

    conditions = weather.get_condition()
    print("Current weather condition: " + str(conditions))
    print("STATUS: auto-wallpaper is running...")

    today_date = datetime.date.today()                                          # example: 2026-06-18
    twilight_api = functions.get_twilight_api(today_date)                       # returns filtered json
    today_sunrise = functions.get_sunrise_datetime(twilight_api, today_date)    # return sunrise datetime object
    today_sunset = functions.get_sunset_datetime(twilight_api, today_date)      # return sunset datetime object
    now = datetime.datetime.now()                                               # return the datetime object at this moment 

    print("sunrise: " + str(today_sunrise))
    print("sunset:  " + str(today_sunset))
    print("now:     " + str(now))

    # if now is after sunset wait until midnight 
    if(now > today_sunset):
        print("STATUS: it is after sunset and before midnight")
        tmmr_date = today_date + datetime.timedelta(days=1)
        functions.set_wallpaper(night_wallpaper)

        while(today_date < tmmr_date):
            print("waiting for midnight")
            time.sleep(60)

    # if now is before sunrise wait until sunrise 
    elif(now < today_sunrise):
        print("STATUS: it is before sunrise the next day")
        functions.set_wallpaper(night_wallpaper)

        while(now < today_sunrise):
            print("waiting for sunrise")
            time.sleep(60)

    # if now is after sunrise wait until sunset 
    else:
        print("STATUS: it is after sunrise and before sunset")
        functions.set_wallpaper(day_wallpaper)

        while(now < today_sunset):
            print("wait for sunset and check wallpaper against weather")
            time.sleep(60)