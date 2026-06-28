data = [ { "name":"Gokul" , "age":29},{"name":"Srini","age":18},{"name":"Vasan" , "age":30}, {"name":"Keerthi", "age": 17} , {"name":"kani","age":21}] #initializing dict
new_list = list(map(lambda X:X["name"],filter(lambda X:X["age"] > 18,data))) #filtering based on 18 and iterating through the data list
print(new_list) #Display statement