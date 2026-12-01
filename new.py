# num1 = int(input("Enter 1st number: "))
# num2 = int(input("Enter 2nd number: "))
# print("Enter the Operation you want: ")
# print("1 for addition")
# print("2 for substraction")
# print("3 for multiplication")
# print("4 for modulo")
# print("5 for exponentiation")
# print("6 for Floor division")
# print("7 for division")

# operation = input("Enter your choice of operation")
# print(operation)
# if operation == "1":
#     print("addition:", num1 + num2)
# elif operation == "2":
#     print("substratino: ", num1 - num2)
# elif operation == "3":
#     print("multiplication ", num1 * num2)
# elif operation == "4":
#     print("modulo ", num1 % num2)
# elif operation == "5":
#     print("exxponentiatino): ", num1 ** num2)
# elif operation == "6":
#     print("Floor Division:", num1 // num2)
# elif operation == "7":
#     print("Division:", num1 / num2)
# else:
#     print("Invalid Choice!")


# n = int(input("Enter a numbr: "))

# for i in range(1, n + 1):
#     for j in range(i, 0, -1):
#         print(j, end=" ")
#     print()
        

#ASSIGNMENT 3
# def has_unique_chars(s):
#     if len(s)>128:
#         return False
#     seen = [False] * 128
#     for char in s:
#         val = ord(char)
#         if seen[val]:
#             return False
#         seen[val] = True
#     return True


# def abc(a,b):
#     return a+b

# print(abc(4,3))
# x = lambda a,b:a+b
# y = lambda a,b,c,d:a*b*c*d
# a = lambda X:X%2==0
# print(a(3))
# print(a(6))
# print(x,(8,7))
# print(y(2,3,4,5))

# def xyz(n):
#     return n*n
# l1=[3,7,2,5,8]
# l2=[]

# for i in l1:
#     x=xyz(i)
#     l2.append(x)

# print(l2)


# xyz = lambda n: n*n
# l1 = [3,7,2,5,8]
# l2 = []
# for i in l1:
#     x=xyz(i)
#     l2.append(x)

# print(l2)

# fruits = ["mango", "orange", "apple", "banana"]
# for x in fruits:
#     print(x)
# print(type(fruits))
# print(len(fruits))
# print(fruits[3])
# for i in range(2):
#     for j in (range(4)):
#         print(i*j)
#         print(i, end=", ")
# print(range(4))

# for i in range(4):
#     for j in range(i):
#         print(j)
    
# TIME MODULE
# import time
# print(time.ctime())
# print("hello")
# time.sleep(5)
# print("world")
# time.sleep(2)
# print("bahahahahahaha")


#RANDOM MODULE PRINTS A RANDOM NUMBER FROM THE LIST
# import random
# l1=[44,33,534,"hi", "hello"]
# x=random.choice(l1)
# print(x)


# computer will print some colors for user and user will have to guess the correct color that computer has picket. its a game
# import random
# import time
# colors = ["violet", "indigo", "blue", "green" "yellow", "orange", "red"]
# selected = random.choice(colors)
# print("Guess the color seelected by me: ")
# print("here are the colors", colors)
# user = input("Enter your choice: ")
# if user == selected:
#     print("correct answer")
# else:
#     print("wrong answer")
#     time.sleep(3)
#     print("correct answer: ", selected)


#ERROR HANDLING
# The try block contains the code that Python attempts to execute.
# If an error occurs inside the try block, Python skips the remaining statements in that block and executes the except block.
# The else block executes only when the try block completes successfully without any errors. If both addition and division are successful, Python displays "lol" at the end.

#try: 
#     x=int(input("Enter your First number: "))
#     y=int(input("Enter your second number: "))
#     print(x+y)
#     print(x/y)
# except:
#     print("ZeroDivisionError: division by zero: Try Again")
#     y=int(input("Enter 2nd number: "))
#     print(x/y)
# else:
#     print("lol")
# finally:
#     print("Program exectued succesfully")

# num1 = int(input("Enter 1st number: "))
# num2 = int(input("Enter 2nd number: "))

# result = num1 * num2
# print(result)

# s1 = "5"
# s2 = 5
# print(s1*s2)


# n=int(input("Enter your number: "))
# x=0
# for i in range(2,n):
#     if n%i==0:
#         x=1
# if x==0:
#     print("prime number")
# else:
#     print("not a prime number")



# try:
#     x=int(input("Enter your number: "))
#     print(x*10)
#     break
# except:
#     print("Error! Try Again")
#     x=int(input("Enter a Number: "))
#     print(x*10)


# while True:
#     try:
#         x = int(input("Enter your number: "))
#         print(x * 10)
#         break  # Exit the loop once a valid number is entered
#     except ValueError:
#         print("Error! Try Again")

# n=input("Enter your name")
# print(n)

#FILE HANDLING CREATING AND OPENING A FILE
# n=input("Enter your name: ")
# f=open("new.txt", 'w')
# f.write(n)
# f.close()


# f=open("new.txt", 'r')
# for i in f:
#     print(i)
# f.close()


# def has_unique_chars(s):
#     for i in range(len(s)):
#         for j in range(i+1, len(s)):
#             if s[i]==s[j]:
#                 return False
#     return True
# print(has_unique_chars("Apple"))
# print(has_unique_chars("Bottle"))
# print(has_unique_chars("Mechanic"))
# print(has_unique_chars("Party"))
# print(has_unique_chars("Python"))
# print(has_unique_chars("1234566"))


# def abc(a,b):
#         return a+b

# def xyz(x): #x=abc(3,4)
#         return x+10   #return abc(3,4) + 10 #return 7+10

# print(abc(5,4))
# print(xyz(10))
# print(xyz(abc(3,4)))

# def main(x):
#     def sub():
#         print("hello")
#         x()
#         print("hi")
#     return sub
# @main #main(xyz)
# def xyz():
#     print("akhil")

# xyz()



import sqlite3
con=sqlite3.connect("newdb.db")
c=con.cursor()
# c.execute("""
#           CREATE TABLE teacher(
#               name TEXT,
#               age INTEGER,
#               dep TEXT,
#               salary INTEGER
#           );
# """)

# c.execute("""
#     INSERT INTO Student(name, age, dep)
#     VALUES ('akhil', 24, 'EEE')
#     """)
# con.commit()

# n=input("Enter your name")
# a=int(input("Enter your age"))
# d=input("Enter your Dept")

# c.execute("""
#     INSERT INTO Student(name, age, dep)
#     VALUES(?,?,?);
#     """,(n,a,d))
# con.commit()

c.execute(" SELECT * FROM student")
for i in c.fetchall():
    print(i)