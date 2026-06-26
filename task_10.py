import time


def timer(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"Function {func.__name__} took {end - start:.4f} seconds")
        return result
    return wrapper


numbers = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x * x, numbers))
filtered = list(filter(lambda x: x > 10, squared))


@timer
def heavy_computation(n):
    return sum(i * i for i in range(n))