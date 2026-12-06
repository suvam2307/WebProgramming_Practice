#sequences 
#string-  sequence of characters,Immutable, ordered, indexing and slicing

Name= "Python"
print(Name[0]) #P
print(Name[1]) #y
print(Name[0:3:1])# slicing [start:stop:step]  #Pyt

 #Lists - sequence of elements, Mutable, ordered, indexing and slicing

Names= ["Python", "Java", "C++", "C#"] #list of strings
print(Names) #['Python', 'Java', 'C++', 'C#']
print(Names[0]) #Python
print(Names[1]) #Java
print(Names[0:3:1])# slicing [start:stop:step]  #["Python", "Java", "C++"]

#Tuples - sequence of elements, Immutable, ordered, indexing and slicing

cordinate=(10.0,15.8,20.5) #tuple of float numbers
print(cordinate) #(10.0, 15.8, 20.5)
print(cordinate[0]) #10.0
print(cordinate[1]) #15.8
print(cordinate[0:3:1])# slicing [start:stop:step]  #(10.0, 15.8, 20.5)

#set - sequence of mutable elements, Unordered, indexing and slicing not possible
#These are used to store unique elements

numbers= {10, 20, 30, 40, 50} #set of integers
print(numbers) #{10, 20, 30, 40, 50}

#Dictionaries - sequence of key-value pairs, Mutable, Unordered, indexing and slicing not possible
person= {"name":"John", "age":30, "city":"New York"} #dictionary of strings
print(person)
print(person["name"])
print(person["age"])
person["age"]= 34  #Modifying the value of a key
print(person)
print(person.get("city")) #New York -
person["city"]="Mumbai" #Modifying the value of a key

person["country"] = "India" #adding a new key-value pair
print(person) # {'name': 'John', 'age': 34, 'city': 'New York', 'country': 'India'}