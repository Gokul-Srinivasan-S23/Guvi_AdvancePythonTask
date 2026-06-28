import datetime #imported datetimeobject
x = datetime.datetime.now() #getting current date time
s = lambda x:(x.year,x.month,x.day) #lamnda func to extract year, date,day
year,month,day = s(x) #assiging it to variables
print("Year",{year}) #display statement
print("Month",{month}) #display statement
print("Day",{day}) #display statement
