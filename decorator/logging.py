def log_function(func):
    def wrapper():
        print("Function is starting...")
        func()
        print("Function has finished.")
    return wrapper

@log_function
def display():
    print("Displaying data")

display()