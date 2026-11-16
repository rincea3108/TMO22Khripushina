#20 вариант
# задание 1
x = 30

def show():
    x = 20
    print(x)

show()
print(x)
# Вывод , какой x снаружи функции show() и какой внутри нее : снаружи функции x = 30, внутри функции x = 20

# задание 2
def total(*args):
    return sum(args)
pass 
print(total(20 , 21 , 22))

# задание 3
def person(**kwargs):
    name = kwargs.get('name')
    age = kwargs.get('age')
    return name , age
print(person(name = 'Алла' , age = 21))

# задание 4
def increase(x):
    return x + 5

def apply(func , value):
    return func(value)
pass
print(apply(increase , 5))

# задание 5
def coundown(n):
    if n == 0:
        return
    print(n)
    coundown(n - 1)
coundown(5)

