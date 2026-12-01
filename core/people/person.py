from abc import ABC, abstractmethod

from core.descriptors.age import AgeDescriptor

class Person(ABC):

    age = AgeDescriptor()

    def __init__(
        self,
        name: str,
        age: int
    ) -> None:
        self.name = name
        self.age = age

    # @property
    # def age(self):
    #     return self._age
    #
    # @age.setter
    # def age(self, age: int):
    #     if age < 0:
    #         age = -age
    #     if age > 120:
    #         age = 120
    #     self._age = age

    @abstractmethod
    def hours(
        self,
    ):
        ...

    def __str__(self) -> str:
        return self.name
