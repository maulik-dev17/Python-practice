# Create a Parent class and Child class.

# class Parent:
#     def __init__(self, name):
#         self.name = name

#     def show_name(self):
#         print("Name : ", self.name)
# class Child(Parent): 
#     def __init__(self, name, age):
#         super().__init__(name)
#         self.age = age

#     def show_age(self):
#         print("Age : ", self.age)

# child = Child("Maulik", 23)
# child.show_name()
# child.show_age()

# Create a Person class and Student class.

# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def show_person(self):
#         print("Name:", self.name)
#         print("Age:", self.age)


# class Student(Person):
#     def __init__(self, name, age, course):
#         super().__init__(name, age)
#         self.course = course

#     def show_student(self):
#         self.show_person()
#         print("Course:", self.course)


# student = Student("Maulik", 22, "Python")

# student.show_student()

# Create an Animal class and Dog class.

# class Animal:
#     def __init__(self, name):
#         self.name = name
#     def eat(self):
#         print(self.name,"is eating")
# class Dog(Animal):
#     def bark(self):
#         print(self.name, "is barking")

# dog = Dog("Tommy")

# dog.eat()
# dog.bark()

# Create a Vehicle class and Bike class.

# class Vehicle:
#     def __init__(self, brand):
#         self.brand = brand
#     def start(self):
#         print(self.brand, "vehical is starting")

# class Bike(Vehicle):
#     def ride(self):
#         print(self.brand, "bike is riding")

# bike = Bike("Honda")

# bike.start()
# bike.ride()

# Demonstrate single inheritance.

# class Father:
#     def father_property(self):
#         print("Father owns a house")

# class Son(Father):
#     def son_property(self):
#         print("Son owns a bike")

# son = Son()

# son.father_property()
# son.son_property()

# Demonstrate multilevel inheritance.

# class Grandfather:
#     def grandfather_method(self):
#         print("I am Grandfather")

# class Father(Grandfather):
#     def father_method(self):
#         print("I am Father")

# class Son(Father):
#     def son_method(self):
#         print("I am Son")

# son = Son()

# son.grandfather_method()
# son.father_method()
# son.son_method()

# Demonstrate multiple inheritance.



# Demonstrate hierarchical inheritance.



# Use the super() function.



# Create an Employee class and Manager class.