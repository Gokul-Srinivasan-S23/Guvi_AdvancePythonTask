numbers = [1,2,3,4,5,6] #Initializing the list
new_list = [x*x for x in numbers if (lambda y: y%2 == 0 (x)] #list comprehension to iterate and lambda fucntion to filter
print(new_list) #display