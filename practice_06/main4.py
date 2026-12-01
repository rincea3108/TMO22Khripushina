#вариант 20
class Employee:
    def __init__(self , name):
        self.name = name

    def work(self):
        return 'Общее действие'

class Teacher(Employee):
    def __init__(self , name , subject):
        super().__init__(name)
        self.subject = subject

    def work(self):
        return 'Обьясняет тему'

class Cook(Employee):
    def work(self):
        return 'Готовит обед'

first = Teacher('Анна 4' , 'Python')
second = Cook('Иван 4')
print(first.name , first.work())
print(second.name , second.work())
print(first.subject)

    