def counter(func):
    count: int = 0

    def inner(*args, **kwargs):
        nonlocal count
        count += 1
        print(f"Function {func.__name__} was called {count} times.")
        return func(*args, **kwargs)

    return inner

@counter
def add(a, b):
    return a + b

print(add(10, 20))

print(add(10, 20))

print(add(10, 20))