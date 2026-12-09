"""
Лабораторна робота №9. Практична частина.
lab09.py — чотири практичні завдання.
"""


# ===========================================================================
# Завдання 1. Клас Rectangle
# ===========================================================================
class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

    def info(self):
        print(f"{self.width} × {self.height}: площа = {self.area()}, "
              f"периметр = {self.perimeter()}")


def task_1():
    print("Завдання 1. Клас Rectangle")
    rectangles = [Rectangle(5, 3), Rectangle(10, 4)]
    for rectangle in rectangles:
        rectangle.info()


# ===========================================================================
# Завдання 2. Клас Student
# ===========================================================================
class Student:
    def __init__(self, name, grades=None):
        self.name = name
        self.grades = list(grades) if grades else []

    def add_grade(self, grade):
        if 1 <= grade <= 12:
            self.grades.append(grade)
            return True
        print(f"Оцінка {grade} не додається.")
        return False

    def average(self):
        if not self.grades:
            return 0
        return sum(self.grades) / len(self.grades)

    def __str__(self):
        return (f"{self.name}: {self.grades}, "
                f"середній = {self.average():.2f}")


def task_2():
    print("\nЗавдання 2. Клас Student")
    student = Student("Ivan Petrenko")
    student.add_grade(10)
    student.add_grade(12)
    student.add_grade(15)
    student.add_grade(9)
    print(student)


# ===========================================================================
# Завдання 3. Група об'єктів Student
# ===========================================================================
def task_3():
    print("\nЗавдання 3. Група об'єктів Student")
    students = [
        Student("Anna", [10, 11, 11]),
        Student("Ivan", [9, 10, 10, 9]),
        Student("Olha", [11, 12, 11]),
        Student("Petro", [8, 9, 10]),
        Student("Maria", [12, 11, 11]),
    ]

    for student in students:
        print(f"{student.name} — {student.average():.2f}")

    best_average = max(student.average() for student in students)
    winners = [student for student in students
               if student.average() == best_average]

    print(f"Найкращий результат ({best_average:.2f}):")
    for student in winners:
        print(f"  {student.name} — {student.average():.2f}")


# ===========================================================================
# Завдання 4. Клас Wallet
# ===========================================================================
class Wallet:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            print(f"Помилка: сума поповнення має бути додатною ({amount})")
            return False
        self.balance += amount
        print(f"{self.owner}: поповнення +{amount}, баланс {self.balance}")
        return True

    def withdraw(self, amount):
        if amount <= 0:
            print(f"Помилка: сума списання має бути додатною ({amount})")
            return False
        if amount > self.balance:
            print(f"Помилка: недостатньо коштів для -{amount}")
            return False
        self.balance -= amount
        print(f"{self.owner}: списання -{amount}, баланс {self.balance}")
        return True

    def info(self):
        print(f"{self.owner}: баланс {self.balance}")


def task_4():
    print("\nЗавдання 4. Клас Wallet")
    ivan = Wallet("Ivan", 1000)
    olha = Wallet("Olha", 700)

    ivan.deposit(500)
    ivan.withdraw(300)
    ivan.withdraw(2000)
    ivan.deposit(0)

    olha.withdraw(200)
    olha.deposit(100)
    olha.withdraw(0)
    olha.withdraw(5000)

    print("\nПідсумковий стан рахунків:")
    ivan.info()
    olha.info()


def main():
    task_1()
    task_2()
    task_3()
    task_4()


if __name__ == "__main__":
    main()
