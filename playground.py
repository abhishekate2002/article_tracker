
# it is also called as unlimited posiitonal arguments
def add(*arg):
    print(arg[1])
    sum = 0
    for i in arg:
        sum += i 

    return sum 

print(add(2,3,4,5,6))


# for looping thorugh a key values argument we use **kwargs.

def calculate(**kwargs):
    print(kwargs)
    print(kwargs['add'])
    sum = 0
    for key, value in kwargs.items():
        sum += value
    return sum

print(calculate(add = 3, sub = 4, mul = 5))