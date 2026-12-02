# Output:
# HELLO, RAVI


def uppercase(func):
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        return result.upper()

    return wrapper


@uppercase
def greet(name):
    return f"hello, {name}"


print(greet("ravi"))