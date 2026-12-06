# Decorator that doubles the result of any function
def double_result(func):
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        # Call the original function and store it result
        return result * 2
        # Double the result before returning it
    return wrapper

# Apply the decorator to add() 
@double_result
def add(a, b):
    return a + b

print("Result:", add(5, 3))
print("Result:", add(10, 3.5))
