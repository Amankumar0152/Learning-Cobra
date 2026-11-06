# class Person:
#     name = "anonymous"

#     # def changeName(self, name):
#     #     Person.name = name

#     @classmethod
#     def changeName(cls, name):
#         cls.name = name


# p1 = Person()
# p1.changeName("Pirates Aman")
# print(p1.name)
# print(Person.name)

class Student:
    def __init__(self, phy, che, math):
        self.phy = phy
        self.che = che
        self.math = math

        # self.percentage = str((self.phy + self.che + self.math)/3) + "%"

    @property
    def percentage(self):
            return str((self.phy + self.che + self.math)/3) + "%"

stu1 = Student(10, 20, 30)

stu1.math = 43
print(stu1.percentage)