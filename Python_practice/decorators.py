#learn about decorators in python
#Decorators are a way to modify or enhance functions or methods without changing their actual code. They are often used for logging, access control, memoization, and more.


def announce(f):
    def wrapper(*args, **kwargs):
       print(f"about to run {f.__name__} with arguments {args} and keyword arguments {kwargs}")
       result = f(*args, **kwargs)
       print(f"Function {f.__name__} returned {result}")
       return result
    return wrapper

@announce
def add(a, b):
    return a + b

result= add(58,7)
print(result)