class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        print(f"Person created: {self.name}, Age: {self.age}")

    def greet(self):
        return f"Hello, my name is {self.name} and I am {self.age} years old."

person = Person("anuj",19)
print(person.greet())