class Dog:
    def __init__(self,name,color):
        self.name=name
        self.color=color

    def bark(self):
        print(self.name + " woof")

#creating the object
my_dog=Dog("gerald","brown")
my_dog.bark()
