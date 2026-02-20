# #single line comment 
# # name="Issa"  #variable
# # secondName = input("Enter second name: ")
# # secondName="Mary Peter Jane"

# """
# Multiline comment or string
# """


# """
# Data types
#    -text
#    -numbers(integers, float)
#    -list
# """
# # integer
# number = 46545645644
# output = number

# numbertwo= 46545645644
# output = numbertwo

# # float
# amount=20.5
# output= amount
# output = type(amount)

# #complex
# root = -2j
# output = root
# output = type(root)






# # print("===========")   
# # print(output)                #standard output
# # print("===========")

# x = [1, 2, 3]
# y = x
# x.append(4)
# # print(y)

# m = 0
# while m < 20:
#     m = m+3
# # print(m)    

# a = "5"
# b = 2
# # print(a*b)

# r = False
# q = True
# result = r or q and not r
# # print(result) 

# e = 4
# f = 6
# j = 2
# result = (f*j)/ e
# # print(result)

# fruits = ["apple", "banana", "cherry"]
# x, y, z = fruits
# print(x)
# print(y)
# print(z)

# name = "Peter Parker"
# output = name[4]
# print(output)
# output = name[1:6:2]


# output = name
# output = name.upper() #converts to uppercase
# output = name.lower() #converts to lowercase
# output = name.startswith("b") #checks if name starts with "b" 
# output = name.split(" ") #splits the string into a list of substrings based on the specified separator (in this case, an empty string, which splits the string into individual characters)
# output = name.replace("e", "u")#replaces all occurrences of "e" with "u"
# output = name.replace("Peter", "Jane") #replaces all occurrences of "Peter" with "Jane



# print("==========")
# print(output)
# print("==========")

# """and"""

# age = 20
# has_id = True
# if age >= 18 and has_id:
#         print("Access granted")

# """or"""
# is_weekend = False
# is_holiday = True
# if is_weekend or is_holiday:
#      print("You can relax")

#      """not"""

# is_logged_in = False
# if not is_logged_in:
#        print("Please log in")



# """real life example"""
# username = "Issa"
# password = "2222"

# if username == "Issa" and password == "2222":
#        print("Login successful")
# else:
#        print("Access denied")


# def calculator():
#        num1 = pp(input("10"))
#        op = input("Operator(+, -, *, /,):")
#        num2 = (input("5"))

#        if op == "+":
#               return num1 + num2
#        elif op == "-":
#               return num1 - num2
#        elif op == "*":
#               return num1 * num2
#        elif op == "/":
#         if num2 != 0:
#                return num1 / num2 
#         else:"Cannot devide by zero"
#        return "Invalid operator"

# print("Result:", calculator())

# import numpy as np
# import matplotlib.pyplot as plt

# x = np.array([80, 85, 90, 95, 100, 105, 110, 115, 120, 125])
# y = np.array([240, 250, 260, 270, 280, 290, 300, 310, 320, 330])

# plt.title("Sports Watch Data")
# plt.xlabel("Average Pulse")
# plt.ylabel("Calorie Burnage")

# plt.plot(x, y)

# plt.grid()

# plt.show()
# #Two  lines to make our compiler able to draw:
# plt.savefig(sys.stdout.buffer)
# sys.stdout.flush()



#comparison operators
# equal to (==)
# not equal to (!=)
# greater than (>)
# less than (<)
# greater than or equal to (>=)
# less than or equal to (<=)

# output = (x = y)
# output = (x > y) # greater than (>)
# output = (x < y) # less than (<)
# output = type(output)
# output = (x>=y) # greater than or equal to (>=)
# output = (x<=y) # less than or equal to (<=)
# output = (x==y) # equal to (==)
# output = (x != y) # not equal to (!=)


age = 17
year = 2026

output = ( {2027 >= year} and {age <= 18})
output = ({2027 >= year}and {age == 18})

output = not ({2027 >= year} and {age <= 18})
output = not ({2027 >= year} or {age <= 18})

x = 10
y = 20


i=0
x = x+y
x += y
# i = i+1
i += 1
i += 5
i /= 3
i *= 3
i //=3
i *=5
i = 10
i %=20


age = 18 
if age > 18 :
    output = "Able to vote"
else: 
    output = "Ooops! You cannot vote !"

clothing = "t-shirt"
color = "green"

if (clothing == "t-shirt") and (color == "white"):
    result = "Buy the green T-shirt!"
else: 
    result = "Do not buy!"

    print(result)


clothing = "pants"
color = "black"
shoes = "white"
socks = "happy-socks"

if (clothing == "pants") and (color == "green"):
    output = "green is good but we would prefer black for the cold!"

elif (clothing =="pants")and (shoes =="brown"):
    output = "The brown shoes are not part of the wedding theme"

elif (clothing == "pants") and socks.startswith("official"):
    output = "This is a good start!"

elif (clothing == "pants") and socks.startswith("happy") and (color == "black"):
    output = "You Nailed it!!"
else:
    output = "Oii! we are done!"

start = 0
end = 20

while(start <= end):
    print("=> ", start)
    if start == 3:
        break
    start += 1

print("===========")
print(output)
print("===========")


x = 5
y = 3
print(x + y)



import math

x = 5
y = 3

print(x ** y)

print(x % y)

print(math.sqrt(x))

print(math.sin(math.pi / 2))
print(math.cos(math.pi / 2))
print(math.tan(math.pi / 2))

print(math.log(x))
print(abs(-x))
print(round(3.14159, 2))
print(math.pow(x, y))
print(math.ceil(3.2))


name = "Peter Parker"
for letter in name:
    if letter == "k":
        break
    print(letter)

print(not (x == y)) 
print(x > y or x < 4)
print(x > y and x > 4)