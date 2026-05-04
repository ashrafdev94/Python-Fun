name = "Asharf"
age = 18
price = 25.99
print("My name is : ", name)
print("My age is : ", age)
print("My price is : ", price)

# Arthematic Operators

a = 5
b = 2
print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a % b)
print(a ** b)

# Relational Operators

a = 50
b = 20
print (a == b)
print (a != b)
print (a >= b)
print (a > b)
print (a <= b)
print (a < b)

# Assignment operators

num = 10
num += 10
print("num :", num)

# logical operators

a = 50
b = 30
print(not False)
print(not (a > b))

val1 = False
val2 = False
print("AND operator is :", val1 and val2)
print("OR operator is :", (a == b) or (a <= b))

# Type convertion
 
a = int("2")
b = 3.25

print(type(a))
print(a + b)

name = input("Enter your name : ")
print("Welcome : ", name)
print(type(name))

name = input("Enter Your Name : ")
age = (input("Enter Your Age : "))
marks = (input("Enter your Marks : "))

print("Welcome :" , name)
print("Your age is :", age)
print("Your marks is :", marks)


a = int(input("Enter the First : "))
b = int(input("Enter the seccond : "))
sum = a+b
print(sum)

side1 = int(input("Enter the side1 : "))
print("The total area of square is : ", side1*side1)

a = int(input("Enter the First number : "))
b = int(input("Enter the second : "))

print(a >= b)


str1 = "My name is "
print(len(str1))
str2 = "Ashraf"
print(len(str2))
final_str = str1+" "+str2
print(final_str)
print(len(final_str))\

# Indexing

str = "we are studying python programming"
str = str.endswith("ing")
print(str)

str = "we are studying python programming"
str = str.capitalize()
print(str)

str = "we are studying python programming"
str = str.replace("python","javascript")
print(str)

str = "we are studying python programming"
str = str.find("s")
print(str)

str = "We are studying python programming : "
str = str.count("o")
print(str)

name = input("Enter the Name : ")
print("The Length of the string is : ",len(name))

str = "I am Studying $ Python $ Programming $ in $ Youtube"
print("The total numbers of dollars is : ",str.count("$"))

# Conditional Statements
# if
# elif
# else

age = 18

if(age>=18):
    print("Yes you can apply for license")
elif(age<=18):
    print("No you can't apply for license")


light = "yellow"

if(light == "red"):
    print("stop")
elif(light == "green"):
    print("go")
elif(light == "yellow"):
    print("look")
else:
    ("lights are broken")

print("end of code")

age = 15

if(age>=18):
    print("Yes you can apply for license")
else:
    print("No you can't apply for license")

marks = int(input("Enter the marks : "))

if(marks >= 90):
    Grade = "A"
elif(marks >=80 and marks <= 90):
    Grade = "B"
elif(marks >=70 and marks<= 80):
    Grade = "C"
else:
    Grade = "Fail"

print("grade of the student is : ", Grade)

age = int(input("Enter the age --> "))

if(age >= 18):
    if(age >= 80 ):
        print("cannot drive")
    else:
        print("can drive")

num = int(input("Enter the Number = "))
rem = num%2

if(rem == 0):
    print("Even")
else:
    print("odd")


num1 = int(input("Enter the num1 : "))
num2 = int(input("Enter the num2 : "))
num3 = int(input("Enter the num3 : "))

if(num1 >= num2 and num3):
    print("The greatest Number is : ", num1)
elif(num2 >= num1 and num3):
    print("The greatest number is : ",num2)

else:
    num3 >= num1 and num2

num1 = int(input("Enter the number : "))

if(num1 % 7 == 0):
    print("The number is multiple of 7")
else:
    print("NOT multiple of 7")

# Lists & tuples

marks = [56.9,85,56.3,75.1,49]
print(marks)
print(marks[-4:-1])

std = ["Ashraf",92.7,17,'Tumkur']
print(std)
print(type(std))

list = [2,1,3]
list.insert(1,5)
list.remove(1)
list.pop(2)
print(list)

# TUPLES

tuple = (2, 1, 3, 1, 1)
print(tuple.index(3))
print(tuple.count(1))

list1 = [input("Enter the movies name : ")]
print(list1)
print(type(list1))

list = [1, 2, 3, 2, 1]
list.reverse()
copy_list = list.copy()
copy_list.reverse()
if (list == copy_list):
    print("Palindrome")
else:
    print("Not Palindrome")

Grades = ["C","D","A","A","B","B","A"]
Grades.sort()
print(Grades)

# Dictionary & Sets

info = {
    "name" : "apna college",
    "subjects" : ["python","java","C"],
    "topics" : ("dict","set"),
    "age" : 18,
    "is_adult" : True,
    "marks" : 94.4
}

null_dict = {}
null_dict["Name"] = "Shradda"
print(null_dict)

info["name"] = "Ashraf"
info["surname"] = "Ali"
print(info)

student = {
    "name" : "Ashraf",
    "subjects" : {
        "phy" : 98,
        "chem" : 85.3,
        "math" : 95
    }
}

new_dict = {}
new_dict.update({"delhi" : "city"}) 
print(new_dict)

collection  = {2,2,2,6,5,8,"world","world"}

print(collection)
print(len(collection))

set1 = {1, 2, 3}
set2 = {3, 4, 5}
print(set1.intersection(set2))
print(set1)
print(set2)

dict = {
    "table" : ["a piece of furniture","list of facts & figures"],
    "cat" :"a small animal"
}

print(dict)
print(type(dict))

set = {"python","java","C++","python",
       "javascript","java","python","java","C++","C"}

print(set)
print(len(set))

dict = {}
sub1 = int(input("Enter the marks of phy1 : "))
dict.update({"phy" : sub1})

sub2 = int(input("Enter the marks of chem2 : "))
dict.update({"chem" : sub2})

sub3 = int(input("Enter the marks of math3 : "))
dict.update({"math" : sub3})

print(dict)
print(type(dict))

set = {
    ("int",9),
    ("float",9.0)
}
print(set)

count = 1
while count <= 5 :
    print("Hello")
    count += 1

i = 1
while i <= 10 :
    print("apna college",i)
    i+=1

i = 5
while i >= 1 :
    print(i)
    i-=1
   
print("loop ended")

i = 1
while i <= 100:
    print(i)
    i += 1

i = 100
while i >= 1:
    print(i)
    i -= 1


n = int(input("Enter the number : "))
i = 1
while i<=10 :
    print(n*i)
    i+=1

num = [1,4,9,16,25,36,49,64,81,100]

idx = 0
while idx < len(num):
    print(idx)
    idx += 1

heroes = ["ironman","batman","spiderm","batman"]

idx = 0
while idx < len(heroes):
    print(heroes[idx])
    idx += 1


num = (1,4,9,16,25,36,49,64,81,100)

user = int(input("enter the number : "))

i = 0
while i < len(num):
    if(num[i] == user):
        print("Found",i)
        break
    else:
        print("Finding")
    i += 1

i = 1
while i <= 5:
    print(i)
    if(i == 3) :
       break
    i+=1

print("end of loop")

i = 1
while i <= 5 :
    print(i)
    if (i == 4):
        break
    i += 1

print("end of loop")

i = 0 #To print odd numbers
while i <= 10:
    if (i%2 != 0):
        i += 1
        continue
    print(i)
    i += 1

i = 0 #To print even numbers
while i <= 10:
    if (i%2 == 0):
        i += 1
        continue
    print(i)
    i += 1

nums  = [1, 2, 3, 4, 5]
for val in nums:
    print(val)

fruits  = ["Apple","Banan","Mnango","litchi"]
for val in fruits:
    print(val)

tup  = (1, 2, 3, 4, 5, 6, 7, 8, 9)
for val in tup:
    print(val)
print(type(val))

cllg = "apna college"

for char in cllg:
    print(char)
else:
    print("END")

num = (1, 4, 9, 16, 25, 36, 49, 64, 81, 100, 25, 25)

x = int(input("ENter the number : "))
idx = 0
for el in num:
    if(el == x):
        print("FOUND AT",idx)
    idx += 1

num  = [1, 2, 3, 4, 5, 6, 7]

for i in range(5):
    print(i)


for i in range(10):
    print(i)

for i in range(2, 10):
    print(i)

for i in range(2, 10, 2):
    print(i)

for i in range(2, 100, 1): #for Even numbers
    print(i)

for i in range(1, 100, 2): #for odd numbers
    print(i)

for i in range(101, 0, -1):
    print(i)


user = int(input("Enter the numer : "))
for i in range(user, user*11, user):
    print(i)

for i in range(5):
    pass
print("Some useful work")

n = int(input("Enter the Number : "))
sum = 0
i = 1
while i <= n:
    sum += i

    i += 1

print("The total sum is", sum)

n = 5
fact = 1

for i in range(1, n+1):
    fact *= i

print("Factorial = ",fact)

# FUNCTION & RECURTION

def calc_sum(a, b):
    sum = a + b
    print(sum)
    return sum

calc_sum(5, 6)
calc_sum(9, 7)
calc_sum(15, 5)

# function definition
def calc_sum(a, b): # paramaters
    return a + b

sum = calc_sum(178, 2221) #function call; arguments
print(sum)

def print_hello():
    print("Hello")

print_hello()
print_hello()
print_hello()
print_hello()
print_hello()

def avg_num(a, b, c): # Finding the average of 3 numbers using Function
    sum = a + b + c
    avg = sum / 3
    print(avg)
    return avg

avg_num(1, 2, 3)
avg_num(98, 97, 95)

def mul_num(a = 4, b = 2):
    print(a * b)
    return a *b    

mul_num()

cities = ["delhi","gurgoan","noida","pune","mumbai","chennai"]
heroes = ["thor","ironman","captain america","shaktiman"]

def print_len(list):
    print(len(list))
    return list

def print_list(list):
    for item in list:
        print(item, end=" ")

print_list(heroes)
print()
print_list(cities)


n = 5
fac = 1
for i in range(1, n+1):
    fac *= i
print(fac)

def print_fac(n):
    fact = 1
    for i in range(1, n+1):
        fact *= i
    print(fact)

print_fac(6)

def converter(usd_val):
    inr_val = usd_val * 83
    print(usd_val, "USD =", inr_val, "INR")

converter(73)


# Loops Again


count = 1
while count <= 5 :
    print("Hello")
    count += 1

i = 1
while i <= 100000:
    print("ApnaCollege",i)
    i += 1

print(i) 


i = 5
while i>=1:
    print(i)
    i -= 1
print("loop ended")

i = 1
while i <= 100:
    print(i)
    i += 1

print("Loop Ended")

i = 100
while i >= 1:
    print(i)
    i -= 1

print("Loop Ended")

n = int(input("Enter the number : "))
i = 1
while i <= 10:
    print(n*i)
    i += 1

list = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
heroes = ("ironman","thor","superman","batman")

i = 0
while i < len(heroes):
    print(heroes[i])
    i += 1

idx = 0

while idx < len(list):
    print(list[idx])
    idx += 1

tup = (1, 4, 9, 16, 25, 36, 49, 64, 81, 100)

x = int(input("Enter the Num : "))

i = 0
while i < len(tup):
    if (tup[i] == x):
        print("Found at idx :", i)

    else:
        print("Finding...",)
    
    i += 1

tup = (1, 4, 9, 16, 25, 36, 49, 64, 81, 100)

x = 25
if x == len(tup):
    print("found")
else:
    print("Not found")

i = 1

while i < 5:
    print(i)
    if (i == 3):
        break
    i += 1

print("End of Loop")

tup = (1, 4, 9, 16, 25, 36, 49, 64, 81, 100)

x = int(input("Enter the num : "))

i = 1
while i < len(tup):
    if (tup[i] == x):
        print("found at : ",i)
        break
    else:
        print("Not Found")
        i += 1
print("End of Loop")

i = 1
while i <= 10:
    if (i%2 !=0):
        i += 1
        continue
    print(i)
    i += 1


str = "Apna College"

for i in str:
    if (i == 'o'):
        print("O found")
        break
    print(i)
else:
    print("END")

list = (1, 4, 9, 16, 25, 36, 49, 64, 81, 100)

x = int(input("Enter the number : "))

idx = 0

for val in list:
    if (val == x):
        print("Found at : ",idx)
        break
    idx += 1
        
    print(val)

for i in range(10):
    print(i)

for i in range(2, 10, 2):
    print(i)

for i in range(1,101,2):
    print(i)

for i in range(100, 0, -1):
    print(i)

n = int(input("Enter the number : "))

for i in range(n, n*11, n):
    print(i)


n = 5

sum = 0
for i in range(1, n+1):
    sum += i

print("Total sum = ",sum)


n = 10

sum = 0
for i in range(10):
    sum += i

print("Total sum is : ",sum)

n = 7
sum = 0
i = 1
while i <= n:
    sum += i
    i += 1

print("Total sum is : ",sum)

n = int(input("Enter the Num : "))

fact = 1
for i in range(1,n):
    fact *= i
print("Factorial of 5 = ",fact)

# Chapter 6

def calc_sum(a, b):
    sum = a + b
    print(sum)
    return sum
calc_sum(5, 10)
calc_sum(2, 10)
calc_sum(12, 17)

def avg_num(a, b, c):
    avg = (a+b+c)/3
    print(avg)
    return avg

avg_num(1, 2, 3)
avg_num(97, 98, 95)

def cal_prod(a, b=2):
    print(a * b)
    return a*b

cal_prod(1)

list = [7, 5, 68, 2, 1, 45]

def len_list(list=list):
    print(len(list))
    return list

len_list()

fruit = ["apple","mango","banana","orange"]

def print_list(list):
    for i in list:
        print(i,end = " ")

print_list(fruit)
print()


n = 5
fact = 1
for i in range(1,n+1):
    fact *= i
print(fact)


def fact_num(n):
    fact = 1
    for i in range(1, n+1):
        fact *= i
    print(fact)

fact_num(6)

def converter(usd_val):
    inr_val = usd_val * 83
    print(usd_val,"USD =",inr_val,"INR")

converter(73)

for i in range(2, 100, 1): #for Even numbers
    print(i)

for i in range(1, 100, 2): #for odd numbers
    print(i)

def print_num(n):
    for i in range(2, n, 1):
        print("Odd", i)
    for i in range(1, n, 2):
        print("Even", i)
        return n
    
print_num(5)

def check_odd_even(n):
    if n % 2 == 0:
        print("Even")
    else:
        print("Odd")

check_odd_even(5)
check_odd_even(10)