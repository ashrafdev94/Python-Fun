# def func_sum(a,b):
#     sum = a + b
#     print(sum)
# func_sum(10,20)

# def calc_prd(a = 5,b=5):
#     prct = a * b
#     print(prct)
# calc_prd()

# cities = ["delhi","hyderabad","mumbai","Goa"]
# fruits = ["Mango","apple","banana","Lichi"]

# def print_len(list):
#     print(list,end="\n")
# print_len(cities)
# print_len(fruits)

# fruits = ["Mango","apple","banana","Lichi"]
# def print_list(item):
#     print(item,end=" ")
# print_list(fruits)

# n = 5
# fact = 1
# for i in range(1,n+1):
#     fact *= i
# print(fact) 

# num = int(input("Enter the numer : "))
# for i in range()
# def fac_n(n):
#     fact = n*num
#     print(n)
# fac_n(num)


# def converter(usd_val):
#     inr_val = usd_val * 83
#     print(usd_val, "USD =", inr_val, "INR")
# converter(73)

# def show(n):
#     if (n == 0) :
#        return
#     print(n)
#     show(n-1)
# show(5)

# def show(n):
#     if (n == 0) :
#        return
#     print(n)
#     show(n-1)
# show(3)


# def fact(n):
#     if(n == 0 or n == 1):
#         return 1
#     return fact(n-1)*n
# print(fact(6))

# def calc_sum(n):
#     if(n==0):
#         return 0
#     return calc_sum(n-1)+n
# print(calc_sum(10))


# def print_list(list,idx=0):
#     if(idx == len(list)):
#         return
#     print(list[idx])
#     print_list(list, idx+1)
# fruits = ["Apple","Mango","Banana","Lichi"]
# print_list(fruits)


# # File I/O operations

# f = open("demo.txt","r")
# data = f.read()
# print(data)
# print(type(data))
# f.close()

# f = open("demo.txt","a")
# f.write("\nIam a AI&DS student ")
# f.close()

# f = open("demo.txt","r+")
# f.write("thi")

# with open("demo.txt","r") as f:
#     data = f.read()
#     print(data)

# with open("demo.txt","w") as f:
#     data = f.write("Ashraf Ali ")
#     print(data)

# import os
# os.remove("demo.txt")

# f = open("practice.txt","a")
# f.write("Hi everyone \n")
# f.write("we are learning File I/O\n")
# f.write("using python\n")
# f.write("I like programming in Python\n")
# f.close()

# with open("practice.txt","r") as f:
#     data = f.read()

# new_data = data.replace("python","java")
# print(new_data)

# with open("practice.txt","r")as f:
#     data = f.read()
#     print(data)

# OOPS CONCEPTS 

a = 10
b = 20

total = a + b
print(total)
