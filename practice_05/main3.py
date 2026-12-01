class counter:
    def __init__(self , label , value):
        self.label = label
        self.value = value

    def add(self , amount):
        self.value += amount
        return self.value

a = counter('Первый' , 24)
b = counter('Второй' , 21)

print(a.label , a.value)
print(b.label , b.value)
print(a.add(4))
print(a.value , b.value)

