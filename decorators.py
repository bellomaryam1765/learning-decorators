def outer():
    def inner():
        print("hello world")
    inner()
my_python = outer
my_python()

print("Hey beautiful!")