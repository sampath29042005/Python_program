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
l = int(input("Enter a number:"))
if (n%3 == 0 and n%9 == 0) or n%6 == 0 :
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
year = int(input("Enter a year:"))
if year%4 == 0:
    print("It is a leap year",year)
else:
    print("It is not a leap year",year)
# %%
# write a program to dispaly the day of the week based on a number(1-7)
day = int(input("Enter a number (1-7): "))
if day == 1:
    print("Monday")
elif day == 2:
    print("Tuesday")
elif day == 3:
    print("Wednesday")
elif day == 4:
    print("Thursday")
elif day == 5:
    print("Friday")
elif day == 6:
    print("Saturday")
elif day == 7:
    print("Sunday")
else:
    print("Invalid input")

#%%
# write a program to for simple calculator to perform addition, substraction, multiplication, division, modulus, exponent, floor division. based on user choice.
