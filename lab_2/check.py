#Find the largest numbers between 3 numbers. 


a=float(input("enter  first number is:"))
b=float(input("enter second number is:"))
c=float(input("enter third number is:"))

# find the largest number
if a >=b and a >=c:

    largest = a 

elif b >=a and b >= c:

    largest = b
else:
    largest = c


print("The largest number is:", max(a, b, c))





