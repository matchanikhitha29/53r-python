class order:
    def __init__(self,customer,order_id):
        self.customer=customer
        self.order_id=order_id

    def deliver(self):
        print(f"{self.customer} will get his order num {self.order_id} with standard delivery")

class ExpressOrder(order):
    def __init__(self,customer,order_id):
        super().__init__(customer,order_id)
    def deliver(self):
        print(f"{self.customer} will get his order num{self.order_id}")

obj1=order("kiran","ki125")
obj2=order("hairsh","hari153")
obj3=ExpressOrder("naresh","nar134")
print(obj1.__dict__)
print(obj2.__dict__)
print(ExpressOrder.__mro__)