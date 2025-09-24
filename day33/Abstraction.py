# Abstraction : Hiding unnecessary details to the user and showing only necessary features.
# We have a module to perfrom abstraction : abc


# from abc import ABC, abstractmethod
# class WaterFilter(ABC):
#     @abstractmethod
#     def waterPasser(self):
#         pass
# class ColdWater(WaterFilter):
#     def waterPasser(self):
#         print("cold water")
# class Hotwater(WaterFilter):
#     def waterPasser(self):
#         print("hot water")
# class NormalWater(WaterFilter):
#     def waterPasser(self):
#         print("normal water")
# c=ColdWater()
# h=Hotwater()
# n=NormalWater()
# c.waterPasser()
# h.waterPasser()
# n.waterPasser()

from abc import ABC, abstractmethod
class Vehicle(ABC):
    @abstractmethod
    def Purpose(self):
        pass
class Car(Vehicle):
    def Purpose(self):
        print("car is driving")
class Bike(Vehicle):
    def Purpose(self):
        print("bike is driving")
class Truck(Vehicle):
    def Purpose(self):
        print("truck is driving")
car=Car()
bike=Bike()
truck=Truck()
car.Purpose()
bike.Purpose()
truck.Purpose()
