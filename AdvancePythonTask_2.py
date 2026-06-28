from functools import reduce
numbers = [1,2,3,4,5] #Initializing the list
sum = reduce(lambda x,y:x+y,numbers) #reduce function to sum the numbers in the list
print("The sum of numbers in the list ",numbers,"is ",sum) #display statements