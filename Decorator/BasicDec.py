"""
1. What is a decorator in Python?
Interview answer:
"A decorator in Python is a function that takes another function as an argument 
 and extends or modifies its behaviour without changing its original source code.

We commonly use decorators for logging, authentication, authorization, execution time measurement, 
and caching."
"""
def auth_required(func):
    def wrapper(*args, **kwargs):
        print("Before execution")
        result = func(*args, **kwargs)
        print("After execution")
        return result
    return wrapper

@auth_required
def greet(name):
    return f"Welcome {name}"

result = greet("Manish")
print(result)