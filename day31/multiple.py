class A:
    def display(self):
        print("A Class")
class B:
    def display(self):
        print("B Class")
class C(A,B):
    def display(self):
        A().display()
        print("C Class")
        B().display()
obj=C()
obj.display()

# method overriding --> 
