
#set data structures

s= set() #creating an empty set

s.add(1)
s.add(2)
s.add(3)
s.add(4)
s.add(2) #adding a duplicate element will not be added to the set
print(s) #{1, 2, 3, 4}
#removing the element
s.remove(3)

print(s)