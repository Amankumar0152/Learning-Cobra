#del keyword

# class Student:
#     def __init__(self, name):
#         self.name = name

# s1 = Student("Shruti")
# # print(s1.name)
# del s1
# print(s1.name)


#private
# class Account:
#     def __init__(self, acc, acc_pass):
#         self.account_num = acc
#         self.__account_pass = acc_pass

#     def reset_pass(self):
#         print(self.__account_pass)

# acc1 = Account("12345", "abcde")

# print(acc1.account_num)
# print(acc1.account_pass)


#Private(like) attributes & methods
#Conceptual Implementation in Python
#Private attributes & methods are meant to be used only within the class are not accessible from outisde the class
class Person:
    __name = "anonymous"

    def __hello(self ):
        print("Hello Person")

    def welcome(self):
        self.__hello()


p1 = Person()
print(p1.welcome())