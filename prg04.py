import datetime as dt

time = dt.datetime.now()
formatted = time.strftime("%a %b %d %H:%M:%S IST %Y")
print(formatted)