"""
indentation:
it refers to a block of code by using tab space

flow control:
it refers to the order in which statements are executed in a program
type of flow control statements:
1. Conditional statements:
 A conditional stament allows you to make decisions based on conditions.
    a. if: it excute only when the condition is true 
         syntax:
         if condition:
             statement
    b. if-else : it executes when the condition is true, otherwise it executes the else block
         syntax:
         if condition:
             statement
         else:
             statement
    c. if-elif-else: use when you have multiple conditions to check
         syntax:
         if condition1:
             statement1
         elif condition2:
             statement2
        elif condition3:
             statement3
         else:
             statement3
    d. nested if: it is an if statement inside another if statement
    syntax:
    if condition1:
        if condition2:
            statement1
        else:
            statement2

2. Transfer statements
    a. break 
    b. continue 
    c. pass 
3. Iteration statements(loops statements)
    a. for loop
    b. while loop

"""
#%%
# eligibility to vote
age = int(input(" age: "))
if age >= 18:
    print("You can to vote.",age)
if age < 18 and age > 1:
    print("You cannot vote.",age)
else:
    print("invalid")
# %%
marks = int(input("marks: "))
if marks >= 35:
    print("pass")
else:
    print("fail")


# %%
marks = int(input("marks: "))
if marks >= 45 and marks <= 50:
    print("A+")
elif marks >= 40 and marks <=45:
    print("A")
elif marks >= 35 and marks <=40:
    print("B+")
elif marks >= 30 and marks <=35:
    print("B")
else:
    print("fail") 

# %%
n = int(input("Enter a number:"))
if n%2 == 0:
    print("even number")
else:
    print("odd number")


# %%
m = int(input("Enter a integer:"))
if m < 0:
    print("-ve number",m)
elif m == 0:
    print("enter number is zero:",m)
else:
    print("+ve number",m)

#%%
d = int(input("Enter a number:"))
if d%5 == 0:
    print("It is divisible by 5",d)
else:
    print("It is not divisible by 5",d)

#%%
f = int(input("Enter a number:"))
if n%2 == 0 and n%3 == 0 :
    print("It is divisible by 2&3",f)
else:
    print("It is not divisible by 2&3",f)

#%%
n1 = int(input("Enter a number:"))
n2 = int(input("Enter a number:"))
n3 = int(input("Enter a number:"))
if n1 > n2 and n1 > n3:
    print("n1 is greater",n1)
elif n2 > n1 and n2 > n3:
    print("n2 is greater",n2)
elif n3 > n1 and n3 > n2:
    print("n3 is greater",n3)
else:
    print("all are equal",n1,n2,n3)

#%%
l = int(input("Enter a number:"))
if (l%3 == 0 and l%9 == 0) or l%6 == 0 :
    print("yes",l)
else:
    print("no",l)

#%%
val = int(input("value: "))
if val > 1000 and val < 1500:
    print("yes",val)
else:
    print("no",val)
# %%
year = int(input("year:"))
if year%4 == 0:
    print("It is a leap year",year)
elif year%400 == 0 and year%100 != 0:
    print("It is a leap year",year)
else:
    print("It is not a leap year",year)
# %%
day = int(input("day number: "))
if day == 1:
    print("Sunday")
elif day == 2:
    print("Monday")
elif day == 3:
    print("Tuesday")
elif day == 4:
    print("Wednesday")
elif day == 5:
    print("Thursday")
elif day == 6:
    print("Friday")
elif day == 7:
    print("Saturday")
else:
    print("Invalid input")

#%%
calculator = input()
n1 = int(input("Enter a number:"))
n2 = int(input("Enter a number:"))
op = input()
if calculator == "on":
    if op == "+":
        print("Addition:",n1+n2)
    elif op == "-":
        print("Subtraction:",n1-n2)
    elif op == "*":
        print("Multiplication:",n1*n2)
    elif op == "/":
        print("Division:",n1/n2)
    elif op == "%":
        print("Modulus:",n1%n2)
    elif op == "**":
        print("Exponent:",n1**n2)
    elif op == "//":
        print("Floor Division:",n1//n2)
else:
 print("Invalid operator")


#%%
marks = int(input("marks: "))
if marks >= 75:
    if marks >= 90 and marks <= 100:
     print("A+")
    elif marks >= 75 and marks < 90:
     print("A")
    elif marks >100 :
     print("invalid")
else:
    print("B")

#%%
units = float(input("units consumed: "))

if units < 0:
    print("Invalid units.")
elif units <= 100:
    bill = units * 2
elif units <= 200:
    bill = (100 * 2) + (units - 100) * 3
else:
    bill = (100 * 2) + (100 * 3) + (units - 200) * 5

if units >= 0:
    print(f"Total electricity bill:",bill)

#%%
age = int(input("Enter age: "))

if age < 0:
    print("Invalid age.")
elif age < 13:
    print("Child")
elif age >= 13 and age <= 19:
    print("Teenager")
elif age >=20 and age <= 59:
    print("Adult")
else:
    print("Senior Citizen")

#%%
month = int(input("Enter month number (1-12): "))

if month in (12, 1, 2):
    print("Winter")
elif month in (3, 4, 5):
    print("Spring")
elif month in (6, 7, 8):
    print("Summer")
elif month in (9, 10, 11):
    print("Autumn")
else:
    print("Invalid month number.")
#%%
