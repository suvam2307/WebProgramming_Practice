#To see about the lambda function in python
#Lambda functions are anonymous functions defined using the lambda keyword. They can take any number of arguments but can only have one expression. Lambda functions are often used for short, simple operations where defining a full function would be unnecessary.

people =[
    {"Name":"Alice","Age":25},
    {"Name":"Bob","Age":30},
    {"Name":"Charlie","Age":35}
]

# def get_name(person):
#     return person["Name"]

# def get_age(person):
#     return person["Age"]

#Using a noraml function to sort the list of people by their names
#people.sort(key=get_name)

#Trying to sort the list of people by their names using a lambda function
people.sort(key=lambda person: person["Name"])