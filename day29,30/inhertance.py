# inheritance:Accuring methods and attributes from alreay defined into newly created class.
# types of inhertance:

# single inhertance
# mutliple inhertance
# hierarchical inheritance
# multilevel inhertance

# single inheritance
# class parent():
#     def pmethod1(self):
#         print("i am a method from parent")
#     def pmethod2(self):
#         print("i am a second method from parent")
# class child(parent):
#     def cmethod(self):
#         print("i am mathod from child")
#         super().pmethod2() # calling mathod from superclass using super().
# obj1=child()
# obj1.cmethod()
# obj1.pmethod1()
# obj1.pmethod2()


# class user:
#     def __init__(self,name,email):
#         self.name=name
#         self.email=email
# class student(user):
#     def __init__(self,name,email,enrolledcourses):
#         super().__init__(name,email)
#         self.enrolledcourses=enrolledcourses
#     def getcourses(self):
#         print(f"{self.name} is leaning {self.enrolledcourses}")
#     def removecourses(self,course):
#         self.enrolledcourses.remove(course)
#         self.getcourses()
#     def addcourse(self,course):
#         self.enrolledcourses.append(course)
#         self.getcourses()
# class trainer(user):
#     def __init__(self,name,email,courses_training):
#         super().__init__(name,email)
#         self.courses_training=courses_training
#     def getcourses(self):
#         print(f"{self.name} is teaching {self.courses_training}")

# student_obj=student("shanmukh","shannu@gmail.com",["python","html","css"])
# student_obj.getcourses()
# student_obj.removecourses("html")
# student_obj.addcourse("SQL")
# trainer_obj=trainer("harish","harish@gmial.com",["python","html","css"])
# trainer_obj.getcourses()

# multiple inheritance:
# class parent1:
#     def p1method(self):
#         print("i'm a parent1 mathod")
# class parent2:
#     def p2method(self):
#         print("i'm a parent2 mathod")
# class child(parent1,parent2):
#     def cmethod(self):
#         print("i'm a method from child")
        
# obj1=child()
# obj1.p2method()





