def my_decorator(func):
    def wrapper(*args, **kwargs):
        print("=== 函数执行前 ===")
        result = func(*args, **kwargs)
        print("=== 函数执行后 ===")
        return result
    return wrapper


@my_decorator
def say_hello(name):
    print(f"Hello, {name}!")


say_hello("张三")