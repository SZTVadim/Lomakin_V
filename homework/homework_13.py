from abc import ABC, abstractmethod


class Animal(ABC):
    @abstractmethod
    def make_sound(self):
        return "Животное издает звук"


class Dog(Animal):
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def make_sound(self):
        print(f"{self.name} говорит: Гав-гав!")


class Cat(Animal):
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def make_sound(self):
        print(f"{self.name} говорит: Мяу!")


class Zoo:
    def __init__(self, name):
        self.name = name
        self.__animals = []

    def add_animal(self, animal):
        self.__animals.append(animal)

    def get_animals_count(self):
        return len(self.__animals)

    # Сначала дописал такой свой метод, чтобы было можно
    # перебрать в цикле for всех животных, потому что до этого
    # не было возможности получить список животных в зоопарке,
    # кроме как использовать _Zoo__animals:
    # def get_animals(self):
    #     return self.__animals

    # Но потом узнал, что во-первых, это не очень правильно, так как
    # снаружи можно исказить приватный список __animals, например, так:
    # zoo.get_animals().clear() так как мы возвращаем сам объект.
    # Метод __iter__ дает лишь возможность итерировать
    # то, что мы заранее предусмотрели в классе, и повлиять на это
    # извне нельзя. Поэтому решил оставить такую реализацию:

    def __iter__(self):
        return iter(self.__animals)


def animal_sound(animal: Animal):
    """Эта функция - пример полиморфизма, потому что
    она может работать с любым подклассом
    класса Animal, у которого есть метод make_sound()"""
    animal.make_sound()


dog1 = Dog("Бобик", 3)
dog2 = Dog("Шарик", 5)
cat1 = Cat("Мурка", 2)

zoo = Zoo("Городской зоопарк")
zoo.add_animal(dog1)
zoo.add_animal(dog2)
zoo.add_animal(cat1)
print(f"Количетсво животных в зоопарке: {zoo.get_animals_count()}")

# перебор без методов, так как реализовал __iter__()
for animal in zoo:
    animal_sound(animal=animal)

animal = Animal()
# TypeError: Can't instantiate abstract class Animal without
# an implementation for abstract method 'make_sound'.
# Ошибка в том, что нельзя создать экземпляр абстрактного
# класса у которого есть абстрактный метод (make_sound),
# который никак не реализован
