import datetime 

print(datetime.date.today())
print(datetime.timedelta(days=-1))

todayDate = datetime.date.today()

before10Day = todayDate + datetime.timedelta(days=-10)

print(before10Day)