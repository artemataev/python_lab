"""
Лабораторна робота №9. Основи об'єктно-орієнтованого програмування.
class_work.py — 12 демонстраційних прикладів.
"""


# ---------------------------------------------------------------------------
# Приклад 1. Найпростіший клас і створення об'єкта
# ---------------------------------------------------------------------------
class Dog:
    def bark(self):
        print("Гав-гав!")


def example_1():
    print("Приклад 1. Найпростіший клас і створення об'єкта")
    dog = Dog()
    dog.bark()


# ---------------------------------------------------------------------------
# Приклад 2. Конструктор __init__ та атрибути об'єкта
# ---------------------------------------------------------------------------
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def show(self):
        print(f"Точка з координатами ({self.x}; {self.y})")


def example_2():
    print("\nПриклад 2. Конструктор __init__ та атрибути об'єкта")
    p1 = Point(2, 5)
    p2 = Point(-1, 3)
    p1.show()
    p2.show()


# ---------------------------------------------------------------------------
# Приклад 3. Методи з параметрами та поверненням значення
# ---------------------------------------------------------------------------
class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

    def scale(self, factor):
        self.width *= factor
        self.height *= factor
        return self


def example_3():
    print("\nПриклад 3. Методи з параметрами та поверненням значення")
    rect = Rectangle(4, 6)
    print(f"Площа: {rect.area()}, периметр: {rect.perimeter()}")
    rect.scale(2)
    print(f"Після збільшення у 2 рази: {rect.width} × {rect.height}, "
          f"площа = {rect.area()}")


# ---------------------------------------------------------------------------
# Приклад 4. Метод __str__ для текстового подання об'єкта
# ---------------------------------------------------------------------------
class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year

    def __str__(self):
        return f"«{self.title}» — {self.author}, {self.year} р."


def example_4():
    print("\nПриклад 4. Метод __str__")
    book = Book("Кобзар", "Тарас Шевченко", 1840)
    print(book)
    print(f"Назва книги: {book.title}")


# ---------------------------------------------------------------------------
# Приклад 5. Зміна стану об'єкта
# ---------------------------------------------------------------------------
class Counter:
    def __init__(self):
        self.value = 0

    def increment(self):
        self.value += 1

    def reset(self):
        self.value = 0


def example_5():
    print("\nПриклад 5. Зміна стану об'єкта")
    counter = Counter()
    counter.increment()
    counter.increment()
    counter.increment()
    print(f"Значення лічильника: {counter.value}")
    counter.reset()
    print(f"Після скидання: {counter.value}")


# ---------------------------------------------------------------------------
# Приклад 6. Атрибути класу та атрибути екземпляра
# ---------------------------------------------------------------------------
class Circle:
    pi = 3.14159
    created = 0

    def __init__(self, radius):
        self.radius = radius
        Circle.created += 1

    def area(self):
        return Circle.pi * self.radius ** 2


def example_6():
    print("\nПриклад 6. Атрибути класу та атрибути екземпляра")
    c1 = Circle(2)
    c2 = Circle(5)
    print(f"Площа першого кола: {c1.area():.2f}")
    print(f"Площа другого кола: {c2.area():.2f}")
    print(f"Створено об'єктів Circle: {Circle.created}")
    print(f"Значення pi через клас: {Circle.pi}")


# ---------------------------------------------------------------------------
# Приклад 7. Кілька незалежних об'єктів
# ---------------------------------------------------------------------------
class Lamp:
    def __init__(self, name):
        self.name = name
        self.is_on = False

    def toggle(self):
        self.is_on = not self.is_on

    def status(self):
        return "увімкнена" if self.is_on else "вимкнена"


def example_7():
    print("\nПриклад 7. Кілька незалежних об'єктів")
    kitchen = Lamp("Кухня")
    bedroom = Lamp("Спальня")
    kitchen.toggle()
    print(f"{kitchen.name}: {kitchen.status()}")
    print(f"{bedroom.name}: {bedroom.status()}")
    bedroom.toggle()
    print(f"{bedroom.name}: {bedroom.status()}")


# ---------------------------------------------------------------------------
# Приклад 8. Список об'єктів
# ---------------------------------------------------------------------------
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price


def example_8():
    print("\nПриклад 8. Список об'єктів")
    products = [
        Product("Хліб", 25),
        Product("Молоко", 38),
        Product("Сир", 120),
    ]
    total = 0
    for product in products:
        print(f"{product.name} — {product.price} грн")
        total += product.price
    print(f"Разом: {total} грн")


# ---------------------------------------------------------------------------
# Приклад 9. Перевірка даних у методі
# ---------------------------------------------------------------------------
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = 0
        self.set_age(age)

    def set_age(self, age):
        if 0 <= age <= 150:
            self.age = age
            return True
        print(f"Помилка: вік {age} поза діапазоном 0–150")
        return False


def example_9():
    print("\nПриклад 9. Перевірка даних у методі")
    person = Person("Олена", 25)
    print(f"{person.name}: вік {person.age}")
    person.set_age(-5)
    person.set_age(200)
    person.set_age(30)
    print(f"{person.name}: новий вік {person.age}")


# ---------------------------------------------------------------------------
# Приклад 10. Методи, що працюють з колекцією об'єкта
# ---------------------------------------------------------------------------
class ShoppingCart:
    def __init__(self):
        self.items = []

    def add(self, name, price):
        self.items.append(Product(name, price))

    def total(self):
        return sum(item.price for item in self.items)

    def show(self):
        for item in self.items:
            print(f"  {item.name} — {item.price} грн")
        print(f"  Разом: {self.total()} грн")


def example_10():
    print("\nПриклад 10. Методи, що працюють з колекцією об'єкта")
    cart = ShoppingCart()
    cart.add("Яблука", 30)
    cart.add("Банан", 25)
    cart.add("Кава", 150)
    cart.show()


# ---------------------------------------------------------------------------
# Приклад 11. Взаємодія об'єктів
# ---------------------------------------------------------------------------
class Hero:
    def __init__(self, name, health=100, damage=15):
        self.name = name
        self.health = health
        self.damage = damage

    def attack(self, enemy):
        enemy.health -= self.damage
        if enemy.health < 0:
            enemy.health = 0
        print(f"{self.name} атакує {enemy.name}: "
              f"у {enemy.name} залишилося {enemy.health} HP")

    def is_alive(self):
        return self.health > 0


def example_11():
    print("\nПриклад 11. Взаємодія об'єктів")
    hero = Hero("Лицар", damage=60)
    monster = Hero("Дракон", health=100, damage=25)
    hero.attack(monster)
    hero.attack(monster)
    print(f"{monster.name} переможений: {not monster.is_alive()}")


# ---------------------------------------------------------------------------
# Приклад 12. Підсумковий приклад: бібліотека книг
# ---------------------------------------------------------------------------
class Library:
    def __init__(self, name):
        self.name = name
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def find_by_author(self, author):
        return [book for book in self.books if book.author == author]

    def show(self):
        print(f"Бібліотека «{self.name}», книг: {len(self.books)}")
        for book in self.books:
            print(f"  {book}")


def example_12():
    print("\nПриклад 12. Підсумковий приклад: бібліотека книг")
    library = Library("Міська")
    library.add_book(Book("Кобзар", "Тарас Шевченко", 1840))
    library.add_book(Book("Лісова пісня", "Леся Українка", 1911))
    library.add_book(Book("Мина Мазайло", "Микола Куліш", 1929))
    library.show()
    found = library.find_by_author("Тарас Шевченко")
    print(f"Знайдено книг автора: {len(found)}")


def main():
    example_1()
    example_2()
    example_3()
    example_4()
    example_5()
    example_6()
    example_7()
    example_8()
    example_9()
    example_10()
    example_11()
    example_12()


if __name__ == "__main__":
    main()
