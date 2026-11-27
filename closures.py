def adder(start: int = 0):
    count: int = start

    def add(step: int = 1): 
        nonlocal count
        count += step
        return count

    return add

# a = adder(10)
# print(a())
# print(a())
# print(a())


def average_nums():
    count = 0
    summa = 0

    def inner(number: int | float) -> float:
        nonlocal count
        nonlocal summa
        summa += number
        count += 1
        return summa / count

    return inner

# an = average_nums()
# print(an(10))
# print(an(12))
# print(an(19))



from time import perf_counter

def timer():
    start = perf_counter()
 
    def inner():
        return perf_counter() - start

    return inner

# t = timer()
# print(t())
# print(t())


def counter(func):
    count: int = 0

    def inner(*args, **kwargs):
        nonlocal count
        count += 1
        print(f"Функция {func.__name__} вызывалась {count} раз")

        return func(*args, **kwargs)

    return inner

@counter
def add(a,b):
    return a + b

add(10, 20)