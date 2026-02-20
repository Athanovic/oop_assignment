
from abc import ABC, abstractmethod


class Animal(ABC):

    def __init__(self, name, age):
        # Encapsulation (private attributes)
        self.__name = name
        self.__age = age

    # -------------------------
    # Getter Methods
    # -------------------------
    def get_name(self):
        return self.__name

    def get_age(self):
        return self.__age

    # -------------------------
    # Setter Methods
    # -------------------------
    def set_name(self, name):
        self.__name = name

    def set_age(self, age):
        if age >= 0:
            self.__age = age
        else:
            print("Age cannot be negative.")

    # -------------------------
    # Abstract Method
    # -------------------------
    @abstractmethod
    def speak(self):
        """
        Abstract method that must be implemented
        by all subclasses.
        """
        pass


class Dog(Animal):
    """
    Dog class inherits from Animal.
    Demonstrates Inheritance and Polymorphism.
    """

    def speak(self):
        print(f"{self.get_name()} says: Woof!")


class Cat(Animal):
    """
    Cat class inherits from Animal.
    Demonstrates Inheritance and Polymorphism.
    """

    def speak(self):
        print(f"{self.get_name()} says: Meow!")