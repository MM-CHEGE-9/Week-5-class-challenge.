class Smartphone:
    def __init__(self, brand, model, storage):
        self.brand = brand
        self.model = model
        self.storage = storage

    def call(self, number):
        print(f"Calling {number} from {self.brand} {self.model}")

    def text(self, message):
        print(f"Sending text: {message} from {self.brand} {self.model}")

class SmartPhoneWithCamera(Smartphone):
    def __init__(self, brand, model, storage, camera_megapixels):
        super().__init__(brand, model, storage)
        self.camera_megapixels = camera_megapixels

    def take_photo(self):
        print(f"Taking photo with {self.camera_megapixels} MP camera on {self.brand} {self.model}")

class Animal:
    def __init__(self, name):
        self.name = name

    def move(self):
        pass  # Abstract method

class Dog(Animal):
    def move(self):
        print(f"{self.name} is running on four legs")

class Cat(Animal):
    def move(self):
        print(f"{self.name} is sneaking quietly")

class Bird(Animal):
    def move(self):
        print(f"{self.name} is flying through the sky")

if __name__ == "__main__":
    # Assignment 1: Smartphone classes
    phone = Smartphone("Apple", "iPhone 14", "128GB")
    phone.call("123-456-7890")
    phone.text("Hello!")

    camera_phone = SmartPhoneWithCamera("Samsung", "Galaxy S23", "256GB", 50)
    camera_phone.take_photo()

    # Activity 2: Polymorphic animals
    dog = Dog("Buddy")
    cat = Cat("Whiskers")
    bird = Bird("Tweety")

    animals = [dog, cat, bird]
    for animal in animals:
        animal.move()