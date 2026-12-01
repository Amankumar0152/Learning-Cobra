#Question 
class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius ** 2

    def perimeter(self):
        return 2 * 3.14 * self.radius

c1 = Circle(21)
print(c1.area())
print(c1.perimeter())

#Question

class Employee:
    def __init__(self, role, dept, salary):
        self.role = role
        self.dept = dept
        self.salary = salary

    def showDetails(self):
        print("role: ", self.role)
        print("dep: ", self.dept)
        print("salary: ", self.salary)

class Engineer(Employee):
    def __init__(self, name, age):
        self.name = name
        self.age = age
        super().__init__("Engineer", "IT", "65000")

    # def showDetails(self):
    #     print("Name: ", self.name)
    #     print("Age: ", self.age)
    #     print("dept: ", self.dept)
    #     print("role: ", self.role)
    #     print("salary: ", self.salary)

engg1 = Engineer("Aman", 25, "accountant", "Finance", "60000")
engg1.showDetails()

