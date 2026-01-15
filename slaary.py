#Calculate employee income tax based on the following formula: 
#Tax = 0.25 * (monthly income * 11 – number of kids * 450) 
#Your program will display the name of the employee and amount of tax on the screen. 


name=input("enter employee name:")
monthly_salary=float(input("enter the manthly salary of employee:"))
kids=int(input("number of kids:"))

tax=0.25 * (monthly_salary * 11 - kids * 450)

print("\n employee", name)
print("employee salary ", tax)
 