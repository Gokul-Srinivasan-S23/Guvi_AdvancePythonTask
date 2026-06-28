x =input("Enter a number") #getting the input
s = lambda x:x.replace('.','',1).isdigit() #lambda fucntion to validate the input 
if s(x): #based on lambda return it will go inside if it is true
	print("It is a number")
else: # if it is false
    print("It is not a number")