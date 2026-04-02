dict_days = {'mon': 1,
             'tue':2,
             'wed':3,
             'thu':4,
             'fri':5,
             'sat':6,
             'sun':7
             }

#rev = [(v,k) for k,v in dict_days.items()] #list of tuples with key , val reversed

def find_day(day, k):
    if dict_days[day]:
        a = dict_days[day]
        x = k %7
        b = x + a
        rev=[k for k, v in dict_days.items() if v==b]
        print(rev)
    else:
        print("give a valid day")



find_day('nn',1)
