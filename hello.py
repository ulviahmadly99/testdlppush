"""
Object-Oriented Programming Example in Python
Demonstrates classes, inheritance, encapsulation, and polymorphism
"""

from abc import ABC, abstractmethod
from typing import List


class Animal(ABC):
    """Abstract base class for all animals"""
    
    def __init__(self, name: str, age: int):
        self._name = name  # Protected attribute
        self._age = age
        self.__id = id(self)  # Private attribute
    
    @property
    def name(self) -> str:
        """Getter for name (encapsulation)"""
        return self._name
    
    @name.setter
    def name(self, value: str):
        """Setter for name with validation"""
        if not value or not isinstance(value, str):
            raise ValueError("Name must be a non-empty string")
        self._name = value
    
    @property
    def age(self) -> int:
        return self._age
    
    @age.setter
    def age(self, value: int):
        if value < 0:
            raise ValueError("Age cannot be negative")
        self._age = value
    
    @abstractmethod
    def make_sound(self) -> str:
        """Abstract method - must be implemented by subclasses"""
        pass
    
    @abstractmethod
    def move(self) -> str:
        """Abstract method for movement"""
        pass
    
    def get_info(self) -> str:
        """Common method for all animals"""
        return f"{self._name} is {self._age} years old"
    
    def __str__(self) -> str:
        return f"{self.__class__.__name__}: {self.get_info()}"


class Dog(Animal):
    """Dog class inheriting from Animal"""
    
    def __init__(self, name: str, age: int, breed: str):
        super().__init__(name, age)
        self.breed = breed
        self._energy_level = 100
    
    def make_sound(self) -> str:
        return "Woof! Woof!"
    
    def move(self) -> str:
        return f"{self._name} runs around energetically"
    
    def fetch(self) -> str:
        if self._energy_level > 20:
            self._energy_level -= 20
            return f"{self._name} fetches the ball!"
        return f"{self._name} is too tired to fetch"
    
    def get_info(self) -> str:
        return f"{super().get_info()}, breed: {self.breed}, energy: {self._energy_level}%"


class Cat(Animal):
    """Cat class inheriting from Animal"""
    
    def __init__(self, name: str, age: int, indoor: bool = True):
        super().__init__(name, age)
        self.indoor = indoor
        self._lives_remaining = 9
    
    def make_sound(self) -> str:
        return "Meow!"
    
    def move(self) -> str:
        return f"{self._name} prowls silently"
    
    def climb(self) -> str:
        return f"{self._name} climbs up high with grace"
    
    def get_info(self) -> str:
        location = "indoor" if self.indoor else "outdoor"
        return f"{super().get_info()}, {location} cat, lives: {self._lives_remaining}"


class Bird(Animal):
    """Bird class inheriting from Animal"""
    
    def __init__(self, name: str, age: int, can_fly: bool = True):
        super().__init__(name, age)
        self.can_fly = can_fly
        self._altitude = 0
    
    def make_sound(self) -> str:
        return "Tweet! Tweet!"
    
    def move(self) -> str:
        if self.can_fly:
            return f"{self._name} soars through the sky"
        return f"{self._name} hops along the ground"
    
    def fly(self, height: int) -> str:
        if not self.can_fly:
            return f"{self._name} cannot fly"
        self._altitude = height
        return f"{self._name} flies to {height} feet"


class AnimalShelter:
    """Class demonstrating composition and aggregation"""
    
    def __init__(self, name: str):
        self.name = name
        self._animals: List[Animal] = []
        self._capacity = 50
    
    def add_animal(self, animal: Animal) -> bool:
        """Add an animal to the shelter"""
        if len(self._animals) >= self._capacity:
            print(f"Shelter is at capacity ({self._capacity})")
            return False
        
        self._animals.append(animal)
        print(f"Added {animal.name} to {self.name}")
        return True
    
    def remove_animal(self, animal_name: str) -> bool:
        """Remove an animal from the shelter"""
        for animal in self._animals:
            if animal.name.lower() == animal_name.lower():
                self._animals.remove(animal)
                print(f"Removed {animal_name} from {self.name}")
                return True
        print(f"Animal {animal_name} not found in shelter")
        return False
    
    def make_all_sounds(self) -> None:
        """Demonstrate polymorphism - same method, different behaviors"""
        print(f"\nAll animals in {self.name} are making sounds:")
        for animal in self._animals:
            print(f"{animal.name}: {animal.make_sound()}")
    
    def exercise_animals(self) -> None:
        """Demonstrate polymorphism with movement"""
        print(f"\nExercise time at {self.name}:")
        for animal in self._animals:
            print(f"- {animal.move()}")
    
    def get_shelter_info(self) -> str:
        """Get information about the shelter"""
        animal_types = {}
        for animal in self._animals:
            animal_type = type(animal).__name__
            animal_types[animal_type] = animal_types.get(animal_type, 0) + 1
        
        info = f"{self.name} - {len(self._animals)}/{self._capacity} animals\n"
        for animal_type, count in animal_types.items():
            info += f"  {animal_type}s: {count}\n"
        return info
    
    def __len__(self) -> int:
        """Allow len() function to work with shelter"""
        return len(self._animals)
    
    def __iter__(self):
        """Make shelter iterable"""
        return iter(self._animals)


# Demonstration function
def demonstrate_oop():
    """Function to demonstrate all OOP concepts"""
    print("=== Object-Oriented Programming Demo ===\n")
    
    # Create animal instances
    dog1 = Dog("Buddy", 3, "Golden Retriever")
    dog2 = Dog("Max", 5, "German Shepherd")
    cat1 = Cat("Whiskers", 2, indoor=True)
    cat2 = Cat("Shadow", 4, indoor=False)
    bird1 = Bird("Tweety", 1, can_fly=True)
    bird2 = Bird("Penguin", 6, can_fly=False)
    
    # Create shelter
    shelter = AnimalShelter("Happy Paws Shelter")
    
    # Add animals to shelter
    animals = [dog1, dog2, cat1, cat2, bird1, bird2]
    for animal in animals:
        shelter.add_animal(animal)
    
    print(f"\n{shelter.get_shelter_info()}")
    
    # Demonstrate polymorphism
    shelter.make_all_sounds()
    shelter.exercise_animals()
    
    # Demonstrate individual animal behaviors
    print(f"\n=== Individual Animal Behaviors ===")
    print(f"{dog1.fetch()}")
    print(f"{cat1.climb()}")
    print(f"{bird1.fly(100)}")
    print(f"{bird2.fly(50)}")
    
    # Demonstrate encapsulation
    print(f"\n=== Animal Information ===")
    for animal in shelter:
        print(f"{animal}")
    
    # Demonstrate property setters with validation
    print(f"\n=== Property Validation Demo ===")
    try:
        dog1.age = -5  # This should raise an error
    except ValueError as e:
        print(f"Error: {e}")
    
    try:
        cat1.name = ""  # This should raise an error
    except ValueError as e:
        print(f"Error: {e}")
    
    print(f"\nValid age change: {dog1.name} age changed from {dog1.age} to 4")
    dog1.age = 4
    print(f"New age: {dog1.age}")


if __name__ == "__main__":
    demonstrate_oop()