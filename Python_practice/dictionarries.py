#To see  and  practice the concept of dictionaries

houses = {"harry":"Gryffindor","Darco":"Slytherin"}

houses["Luna"]= "Ravenclaw" #adding a new key-value pair to the dictionary
print(houses) #{'harry': 'Gryffindor', 'Darco': 'Slytherin', 'Luna': 'Ravenclaw'}

houses["Ron"]= "Gryffindor" #adding a new key-value pair to the dictionary
print(houses)

print(houses["harry"]) #accessing the value of a key in the dictionary

#to remove a key-value pair from the dictionary we can use pop method
houses.pop("Ron") #removing the key-value pair with key "Ron" from the dictionary
print(houses)

