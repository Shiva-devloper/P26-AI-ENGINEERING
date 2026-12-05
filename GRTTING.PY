hours=int(input(" ENTER A HOURS  B/W (0-23)  :-----"))
if hours>23 and hours<0:
    print("INVALID HOURS ")
elif hours>=5 and  hours <=11:
    print(" GOOD MORNING")
elif hours>=12 and hours <=16:
    print(" GOOD AFTERNOON")
elif hours>=17 and hours <=20:
    print(" GOOD EVENING ")
else:
    print(" GOOD NIGHT")


