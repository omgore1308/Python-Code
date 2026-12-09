class Animal():

    def sound(self):
        pass


class Dog(Animal):
    def sound(self):
        self.Dog_sound = "Bark"
        print("Dog sounds :",self.Dog_sound)

class Cat(Animal):
    def sound(self):
        self.Cat_sound = "Meow"
        print("Cat sounds :",self.Cat_sound)



d1 = Dog

Dog().sound()

Cat().sound()
