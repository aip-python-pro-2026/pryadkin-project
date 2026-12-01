from typing import Any


from core.book import Book
from core.chapter import Chapter
from core.database.database import Database
from core.database.file import FileDatabase
from core.descriptors.logger import TimeLogger
from core.people.person import Person
from core.people.librarian import Librarian
from core.people.reader import Reader

l: list[int | float] = [1, 3, 5.5]
t: tuple[int, int, float | int] = (1, 3, 5.5)
d: dict[str, Any] = {
    "data": "123",
    "data2": 321
}


def function(
    a: int | float,
    b: int | float
) -> int | float:
    """
    Функция, которая суммирует 2 числа и число 5
    :arg a: int первое число
    :arg b: int второе число
    :return сумма a + b + 5
    """
    c: int = 5
    return a + b + c


def sum_all(
    a: int,
    /,
    init: int,
    *args: int, # Кортеж переменной длины
    operation: str = '+',  # Параметр после * - всегда Именнованный
    **kwargs: Any # Словарь str, Any - где str, название параметра
):
    print(a)
    sum = init
    print(kwargs)
    print(*args) # Распаковка кортежа
    print(2, 3)
    if operation == '*':
        sum = 1 if init == 0 else init
    for i in args:
        if operation == '+':
            sum += i
        if operation == '*':
            sum *= i
    return sum

def birthday(person: Person) -> Person:
    person.age = person.age + 1
    return person


def database_list(db: Database):
    print(db.many())


def main():
    with TimeLogger() as logger:
        # print(function(1.5, function(3, 5)))
        garry = Book(
            'Joanne Rowling',
            'Harry Potter',
            '26 июня 1997',
            [
                Chapter(
                    1,
                    'В далёком-далёком лесу',
                    'Лес'
                )
            ],
            'fantasy'
        )
        # garry.__name = 'Parry Hotter'
        # print(garry.name())
        # print(dir(garry))
        # print(garry)

        # person = Person("Персонаж", 10)
        # print(person.name)
        # print(person.age)
        # print(person.hours())

        reader_dict = {
            'name': "Павел",
            'age': 20,
        }
        logger.mark()
        reader = Reader("Александр", -210)
        reader2 = Reader(**reader_dict)
        reader.age = -35
        libr = Librarian("Никита", 18, -5000000)
        reader.add_book(garry)
        print(reader)
        print(reader.age)
        print(reader2.name)
        print(libr)
        birthday(libr)
        birthday(reader)
        print(libr.age)
        libr.age = -500
        print(libr.age)
        print(libr.salary, 123, sep='\n', end='\n\n')
        logger.mark()
        libr.__dict__["salary"] = -500
        print(libr.salary)
        db = FileDatabase("database.txt")
        database_list(db)
        print(sum_all(
            6,
            1, 2, 3,  # Позиционный параметр
            operation='*',  # Именнованный параметр (operation - имя параметра)
            user='Паша',
            db='123'
        ))


if __name__ == "__main__":
    main()
