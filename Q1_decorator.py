def show_info(func):
    def wrapper(num):
        print("calling function....")
        result = func(num)
        print("function executed.")
        return result
    return wrapper


@show_info
def square(num):
    return num * num


print("Square:", square(5))