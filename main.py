from animal import Dog, Cat


def main():
    # Create objects
    dog = Dog("Buddy", 3)
    cat = Cat("Whiskers", 2)

    # Polymorphism
    animals = [dog, cat]

    for animal in animals:
        animal.speak()


if __name__ == "__main__":
    main()