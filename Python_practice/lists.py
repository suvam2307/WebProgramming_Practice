#checking the datatstructure of list and methods we use in theh data structure

names= ["Harry", "Ron", "Hermione", "Neville"]

names.append("Luna") #adding a new element to the list
print(names) #['Harry', 'Ron', 'Hermione', 'Neville', 'Luna']

names.insert(1,"Darco") #adding a new element at a specific index

names.remove("Ron") #removing an element from the list

print(names) #['Harry', 'Darco', 'Hermione', 'Neville', 'Luna']

names.pop() #removing the last element from the list

names.sort() #sorting the list in ascending order

names.reverse() #reversing the list

names.clear() #removing all elements from the list

names2= ["Ginny", "Fred", "George"]
names.extend(names2) #adding the elements of names2 to names

print(names)

names3=names.copy() #copying the list to another list
print(names3)

print(f"The length of the list is :{len(names)}")
