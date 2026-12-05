class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def partir_en_pause(self):
        print(f"{self.name} part en pause")

class Developper(Employee):
    def __init__(self, name, salary, code_editor):
        super.__init__(name, salary)
        self.code_editor = code_editor
