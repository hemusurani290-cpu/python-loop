# what is the loop in python
# loop is a block of code that is executed repeatedly
# there are two types of loop in python
# 1. for loop
# 2. while loop

# 1. for loop :- used to iterate over a sequence (like list, tuple, string, etc.)
#syntax : for <variable> in <iterable>:
#         <statement>

# range() function is used to generate a sequence of numbers
# range(start, stop, step)
# start is the starting number (inclusive)
# stop is the ending number (exclusive)
# step is the increment value (default is 1)

# Example 1: print numbers from 0 to 4
for i in range(5):
    print("for loop is :",i)

    #output
    # 0
    # 1
    # 2
    # 3
    # 4

#key points :
#1. range(start,stop)generates numberrs
#2.loop runs fixed number of times

# 2. while loop :- used when we repeat until a condition becomes false.
#syntax : while <condition>:
#         <statement>

# Example 2: print numbers from 0 to 4
i = 0
while i < 5:
    print("while loop is :",i)
    i += 1

    #output
    # 0
    # 1
    # 2
    # 3
    # 4

#key points :
#1. while loop runs until the condition is true
#2.loop runs infinite times if condition is always true


# Loop control statements
# 1. break
# 2. continue
# 3. pass

# 1. break :- used to exit the loop
# Example 3: break
for i in range(5):
    if i == 3:
        break
    print("break statement is :",i)

    #output
    # 0
    # 1
    # 2

# 2. continue :- used to skip the current iteration
# Example 4: continue
for i in range(5):
    if i == 3:
        continue
    print("continue statement is :",i)

    #output
    # 0
    # 1
    # 2
    # 4

# 3. pass :- used to do nothing
# Example 5: pass
for i in range(5):
    pass
    print("pass statement is :",i)

    #output
    # 0
    # 1
    # 2
    # 3
    # 4

#Task 1 :- print numbers 1 to 10 using a for loop.

for i in range(1,11):
    print(i)

    #output
    # 1
    # 2
    # 3
    # 4
    # 5
    # 6
    # 7
    # 8
    # 9
    # 10

# Task 2 :- print even numbers from 1 to 20 using a for loop.
# first way
for i in range(1,21):
    if i % 2 == 0:
        print(i)

        #output
        # 2
        # 4
        # 6
        # 8
        # 10
        # 12
        # 14
        # 16
        # 18
        # 20

# second way
for i in range(2,21,2):
    print(i)

    #output
    # 2
    # 4
    # 6
    # 8
    # 10
    # 12
    # 14
    # 16
    # 18
    # 20

# Task 3 :- print odd numbers from 1 to 15 using a for loop.
# first way
for i in range(1,16):
    if i % 2 != 0:
        print(i)

        #output
        # 1
        # 3
        # 5
        # 7
        # 9
        # 11
        # 13
        # 15

# second way
for i in range(1,16,2):
    print(i)

    #output
    # 1
    # 3
    # 5
    # 7
    # 9
    # 11
    # 13
    # 15

    #opposite 
    for i in range(21,1,-2):
        print(i)
    

# Task 4 :- print each character of the string.

text = "python"
for char in text:
    print(char)

    #output
    # p
    # y
    # t
    # h
    # o
    # n
# Task 5 :- print all the items in the list.

data = ["data","science","AI"]
for item in data:
    print(item)

    # output
    # data
    # science
    # AI

# Task 6 :- find the sum of 1 to 10.

sum = 0
for i in range(1,11):
    sum = sum + i
print("sum of 1 to 10 is :",sum)

    #output
    # 55

# Task 7 :- print multiplication table of 5.

for i in range(1,11):
    # print("5 *",i,"=",5*i)
    print(f"5 * {i} = {5*i}")
    #f = format string ,allows embedding expressions inside strings

    #output
    # 5 * 1 = 5
    # 5 * 2 = 10
    # 5 * 3 = 15
    # 5 * 4 = 20
    # 5 * 5 = 25
    # 5 * 6 = 30
    # 5 * 7 = 35
    # 5 * 8 = 40
    # 5 * 9 = 45
    # 5 * 10 = 50

# Task 8 :- print numbers of all the vowels in the string.

text = "Hello World"
vowels = "aeiouAEIOU"
count = 0
for char in text:
    if char in vowels:
        count += 1
        print(f"number of vowels : {count}")

        #output
        # 3

# Task 9 :- print numbers in reverse order from 10 to 1.

for i in range(10,0,-1):
    print(i)

    #output
    # 10
    # 9
    # 8
    # 7
    # 6
    # 5
    # 4
    # 3
    # 2
    # 1

# Task 10 :- print square of numbers from 1 to 5.

for i in range(1,6):
    print(i*i)

    #output
    # 1
    # 4
    # 9
    # 16
    # 25


