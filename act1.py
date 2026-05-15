from abc import ABC, abstractmethod

class absclass(ABC):
    def print(self,x):
        print("passing value=",x)
    
    @abstractmethod
    def task(self):
        print("we are in abstract class")

class sub(absclass):
    def task(self):
        print("we are in sub class")

obj=sub()
obj.task()
obj.print(10)