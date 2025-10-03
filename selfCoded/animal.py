class Animal:
    def __init__(self, species):
        self.species = species

    def eat(self):
        print(f"{self.species} is eating")
        return True


class Dog(Animal):
    def __init__(self):
        super().__init__("Dog")

    def bark(self):
        return "Dog is barking now"
    
    def eat(self):
        return "This dog eats so much"
    

