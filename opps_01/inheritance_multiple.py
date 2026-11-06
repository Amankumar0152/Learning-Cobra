class A:
    text1 = "Welcome to class A"

class B:
    text2 = "Welcome to class B"

class C(A, B):
    text3 = "Welcome to class C"
    
c1 = C()

print(c1.text2)
print(c1.text1)
print(c1.text3)