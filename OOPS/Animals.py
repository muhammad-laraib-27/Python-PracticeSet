class Animal:
    pass

class pets(Animal):
    pass

class Dog(pets):
    @staticmethod
    def Bark():
        print("The Dog is Barking...bOW BOW...!")

d = Dog
d.Bark()