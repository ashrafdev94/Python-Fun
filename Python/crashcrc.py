# Arthematic Operators

num1 = 10
num2 = 3
print("num1 + num2 = ",num1 + num2)
print("num1 - num2 = ",num1 - num2)
print("num1 * num2 = ",num1 * num2)
print("num1 / num2 = ",num1 / num2) #division
print("num1 // num2 = ",num1 // num2) #floor division without showing after point numbers
print("num1 ** num2 = ",num1 ** num2) #power
print("num1 % num2 = ",num1 % num2)

# Comparision Operators

x = 8
y = 3
z = 8
print(x>y)
print(x<y)
print(x!=y)
print(x==y)

# Logical Operators

print(x==z and x<y)
print(x==z or x<y)
print(not(False))
print(not(True))

# Strings

name = "Ashraf"
print(name)

print(name[1:3]) # String slicing
print(name[1:4])

print(name.upper())
print(name.count("r"))

# Taking User Input

name = input("Enter the Name : ")
print(name + " Ali") #For String

num = int(input("Enter the Number : "))
print(num + 15)

# practice QS

a = int(input("Enter the number 1 : "))
b = int(input("Enter the number 2 : "))

print(a+b)

side = int(input("Enter the Side of square : "))
print(side ** 4)

num1 = int(input("Enter the number 1 : "))
num2 = int(input("Enter the number 2 : "))
average = (num1+num2)/2
print("The average of 2 numbers is : ",average)

# Mean
import statistics
numbers = [3,6,7,4,9]
mean = statistics.mean(numbers)
print("The Mean is : ",mean)

#Median
import statistics
numbers = [3,6,7,4,9]
median = statistics.median(numbers)
print("The Median is : ",median)

#Mode
import statistics
numbers = [3,6,7,4,9]
mode = statistics.mode(numbers)
print("The Mode is : ",mode)

a = int(input("Enter the number1 : "))
b = int(input("Enter the number 2 : "))

if(a >= b):
    print(True)
else:
    print(False)

name = input("Enter the name : ")
print(len(name))


num1 = int(input("Enter the Number : "))

if(num1 % 2 == 0):
    print(num1," : Is Even number")
else:
    print(num1,": Is Odd number")

num1 = int(input("Enter the Number 1 : "))
num2 = int(input("Enter the Number 2 : "))
num3 = int(input("Enter the Number 3 : "))

if(num1 >= num2 and num1>=num3 ):
    print("The greatest is : ",num1 or num2)
elif(num2 >= num1 and num2>=num3):
    print("The Greatest is : ",num2)
else:
    print("The Greatest is : ",num3)

a  = input("LALALALLAL").split()
a.count(["L"])
b = a
b.count(a)
print(a)

# Skill Lab

print("Hello py")

x = 10.0
y = 20
sum = x+y
print("sum =",sum)
print(type(sum))

x = 10
y = "python"
print(y+x)

x = input("Enter the  number : ")
x = int(x)
print(type(x))

a = int(input("Enter the number 1 : "))
b = int(input("Enter the number 2 : "))
print("Sum of a and b = ",a + b)
print("dif of a and b = ",a - b)
print("Mul of a and b = ",a * b)
print("Div of a and b = ",a / b)

a,b,c = 10,20,30
print(c)

x=y=z="Orange"
print(x)
print(y)
print(z)


name = input("Enter  your name : ")
Branch = input("Enter the Branch : ")
Register = int(input("Enter the Register number : "))
print("Name : ",name)
print("Branch : ",Branch)
print("Register number : ",Register)

a = "301.4"
print(type(a))
b = float(a)
print(type(b))

# Example for converting string into float
a = "301.4"
print(type(a))
b = float(a)
print(type(b))

# Exapmle for converting integer into string
a = 10
print(type(a))
b = str(a)
print(type(b))


# example for finding liat type
a = ["aa","bbb",10,20]
print(type(a))

# Example for finding tuple
b=(10,20)
print(type(b))

# Example of finding type
c = {} #-------> empty Dict
print(type(c))

# Accessing Characters
name = "John Doe"
print(name[2])
print(name[3])
print(len(name))

first_name = "John"
last_name = "Doe"
full_name = first_name + " "+last_name
print(full_name)

# Repetation
message  = "Hello" " "*3
print(message)

name  = "John Doe"
print(name[0:4])
print(name[5:])

name = "Johne Doe"
print(len(name))

name = "Ashraf Ali"
print(len(name))

