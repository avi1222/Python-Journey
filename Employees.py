class TechDept:
    def __init__(self,name,position,year):
        self.name = name
        self.position = position
        self.year = year

    def honourEmployee(self):
        if self.year >= 3:
            return True
        else:
            return False