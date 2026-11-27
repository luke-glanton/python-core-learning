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

# print(add(10, 20))
# print(add(10, 20))
# print(add(10, 20))


def bold(func):
    def inner(*args, **kwargs):
        print("<b>")
        func(*args, **kwargs)
        print("</b>")
    return inner

def paragraph(func):
    def inner(*args, **kwargs):
        print("<p>")
        func(*args, **kwargs)
        print("</p>")
    return inner

@bold
@paragraph
def say(name: str, age: int):
    print(f"Hello, i'm {name.title()} and i {age} years old")

say("Tyler", 23)