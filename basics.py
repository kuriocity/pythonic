import datetime
def my_decorator(func):
    def wrapper():
        print("Before function ", datetime.datetime.now())
        func()
        print("After function")
    # return wrapper
    # def tp():
    #     pass
    # return tp
    return lambda : func()


""" 
    python doing behind the scenes
    say_hi = my_decorator(say_hi)
    say_hi() 
"""
@my_decorator
def say_hi():
    print("Hi")


say_hi()
