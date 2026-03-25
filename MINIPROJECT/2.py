class Employee:
    company = "Infosys"
    def __init__(self,name):
        self.name = name
e1 = Employee("Arjun")
e2 = Employee("Anjali")
print(e1.name, e1.company)
print(e2.name, e2.company)