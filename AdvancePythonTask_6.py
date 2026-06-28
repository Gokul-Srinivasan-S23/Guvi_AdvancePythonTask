#Lambda function to generate fibonacci
fibonacci = lambda n: [
    (0 if i == 0 else 1 if i == 1 else series.append(series[-1] + series[-2])) 
    for series in [[0, 1]] 
    for i in range(n)
][:n]


n = input("Enter the end value to generate fibonacci series")#getting the input for n
print(fibonacci(n)) #printing the series
