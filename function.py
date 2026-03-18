# what is function?
# A function is a block of the code that runs only when it is called.

# why use functions ?

#1. Avoiding repetition of code
#2. makes program clean & organized
#3. Easy to debug


# syntax : def function_name():
#          <statement>

# Example 1: print "Hello World"
def greet():
    print("Hello World")

# call the function
greet()

#output
# Hello World

#------------------------------------------------------------------------------------------

# function with parameters
# used to pass values to function
# A function can take input values called parameters.
# syntax : def function_name(parameter1, parameter2, ...):
#          <statement>

# Example 2: print "Hello World" with name
def greet(name):
    print("Hello", name)

# call the function
greet("Hemanshi")




# second 

def gret (name="hemu"):
    print(f"hello{name}")
gret()
gret("shreyarth")
gret("AICWs")

#output 
# hello hemu
# hello shreyarth
# hello AICWs   


#------------------------------------------------------------------------------------------

# function with return value
# A function can return a value.
# syntax : def function_name():
#          return <value>

# Example 3: return sum of two numbers
def add(a, b):
    return a + b

# call the function
result = add(10, 20)
print("Sum is :", result)

#output
# Sum is : 30


#Task 1 :- create a function to calculater app and return result.

def add(a,b):
    return a+b

def sub(a,b):
    return a-b

def mul(a,b):
    return a*b

def div(a,b):
    return a/b

print(add(10,20))
print(sub(10,20))
print(mul(10,20))
print(div(10,20))




# Task 2 :- create a function to check if a number is even or odd.

def check_even_odd(num):
    if num % 2 == 0:
        return "Even"
    else:
        return "Odd"

print(check_even_odd(10))
print(check_even_odd(11))

#user define function

num=int(input("Enter a number: "))

def check_even_odd(num):
    if num % 2 == 0:
        return "Even"
    else:
        return "Odd"

print(check_even_odd(num))

#output
# Even
# Odd


#Task 3 :- create a function to find the factorial of a number and get value from user.

num=int(input("Enter a number: "))

def factorial(num):
    if num == 0:
        return 1
    else:
        return num * factorial(num - 1)

print(factorial(num))

#Task 4 :- create a function to find maximum of three numbers take input from user.

num1=int(input("Enter a number: "))
num2=int(input("Enter a number: "))
num3=int(input("Enter a number: "))

def maximum(num1,num2,num3):
    if num1 > num2 and num1 > num3:
        return num1
    elif num2 > num1 and num2 > num3:
        return num2
    else:
        return num3

print(maximum(num1,num2,num3))


#Task 5 :- create a function to check if a string is palindrome or not.

text=input("Enter a string: ")

def palindrome(text):
    if text == text[::-1]:
        return "Palindrome"
    else:
        return "Not a Palindrome"

print(palindrome(text))


#second way

def palindrome(s):
    s=s.reverse("","","")
    return s == s[::-1]

input_str = input("Enter a string: ")
result = palindrome(input_str)
if result == palindrome(input_str):
    print(f"Palindrome")
else:
    print("Not a Palindrome")


#Task 6 :- find the area of circle take radius from user.

radius=int(input("Enter the radius: "))

def area(radius):
    return 3.14 * radius * radius

print(area(radius))


