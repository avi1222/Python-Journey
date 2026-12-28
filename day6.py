from Employees import TechDept

techEmp1 = TechDept("Vasant","Backend Developer",2)
techEmp2 = TechDept("Sagar","Front-end Developer",1)
techEmp3 = TechDept("Mehran","UI/UX",3)
print(techEmp1.name)
print(techEmp2.position)
print(techEmp3.year)

print(techEmp1.honourEmployee())
print(techEmp2.honourEmployee())
print(techEmp3.honourEmployee())