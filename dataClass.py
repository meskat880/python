from dataclasses import dataclass
@dataclass
class Employee:
    first:str
    last:str
    pay:int
    
    
    def fullname(self):
        return self.first +" "+ self.last
    
    
emp1=Employee("Meshkat","Jihad",500000)
print(Employee.fullname(emp1))