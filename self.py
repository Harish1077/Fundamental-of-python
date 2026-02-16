class Dog:
    Species = "Canine"

    def _init_(self, name, age):
        self.name = name
        self.age = age
    
    def bark(self):
        return f"{self.name} say woof"
    def birthday(self):
        self.age += 1
    def birthday(self):
        self.age += 1
        return f"{self.name} is now {self.age} years old"

dog_1 = Dog("Buddy", 2)
dog_2 = Dog("Sony", 3)

print(dog_1.name)
print(dog_1.Species)
print(dog_1.bark())
print(dog_1.birthday())