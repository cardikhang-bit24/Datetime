import datetime
date = datetime.date(2026,5,11)
today =  datetime.datetime.now()
time= datetime.time(4,3,5)
now = datetime.datetime.now()
now= now.strftime("%H-%M-%S")
target_date = datetime.datetime(2026,5,10,12,12,12)
current_date=datetime.datetime(2026,5,11,16,5,5)
if target_date<current_date:
    print("The date has passsed")
else:
    print("The date has not passed")
print()

