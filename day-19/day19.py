"""
Function - It is a block of reuseable code that do specific task

advantages:
code reusable
better code organization
reduce code duplication
easier debugging
easier manintain 
improves readability
make program modular

there are 3 types of functions
                    functions
  |---------------------|--------------------|
  Built in              user                lambda
  function              define              function
    |                    function
    print()
    len()
    sort()
    max()
    min()
    count()

user define function:
-> creating a funtion
-> use the keyword def and follwed by function name and parameter
-> parameter- it is a variable which is used in declaring / creating the function


calling a function
-> while calling the function need function name and argument
-> argument is a value which is passed while calling a function
-> It will get output only after calling a function


                        Types Of Creating A Function
                                        |
    |------------------------|------------------|---------------|
    with p                without p         with p          without p    
    without r             with r            with r          without r
"""

#%%
def greet(name):
    print(f"Hi Myself {name}")
greet('a')
greet('b')
greet('sampath')

# %%
def details(name,age,course):
    print(f"Hi Myself {name} and My age is {age} and my course is {course}")
details("sampath",22,"CSE")
# %%
# With Parameters, Without Return
def greet(name):
    print(f"Hi Myself {name}")
greet('a')

#%%
# Without Parameters, With Return
def greet():
    return "Hi" 
greet()

#%%
# With Parameters, With Return
def greet(name):
    return "Hi Myself",name
greet('a')

#%%

def greet():
    print("Hi Myself")
greet()

#create a function ar op result in 4 ways
#%%
# With Parameters, Without Return
def arith_ops(a, b):
    print("Addition:", a + b)
    print("Subtraction:", a - b)
    print("Multiplication:", a * b)
    print("Division:", a / b)
    print("Modulo:", a % b)
    print("Floor Division:", a // b)
    print("Power:", a ** b)
arith_ops(10, 5)

#%% 
# Without Parameters, With Return
def arith_ops():
    a = 10
    b = 5
    return a + b, a - b, a * b, a / b, a % b, a // b, a ** b

add, sub, mul, div, mod, floor_div, pow = arith_ops()
print("Addition:", add)
print("Subtraction:", sub)
print("Multiplication:", mul)
print("Division:", div)
print("Modulo:", mod)
print("Floor Division:", floor_div)
print("Power:", pow)
# %%
# With Parameters, With Return
def arith_ops(a, b):
    return a + b, a - b, a * b, a / b, a % b, a // b, a ** b

add, sub, mul, div, mod, floor_div, power = arith_ops(10, 5)
print("Addition:", add)
print("Subtraction:", sub)
print("Multiplication:", mul)
print("Division:", div)
print("Modulo:", mod)
print("Floor Division:", floor_div)
print("Power:", power)

#%%
# Without Parameters, Without Return
def arith_ops():
    a = 10
    b = 5
    print("Addition:", a + b)
    print("Subtraction:", a - b)
    print("Multiplication:", a * b)
    print("Division:", a / b)
    print("Modulo:", a % b)
    print("Floor Division:", a // b)
    print("Power:", a ** b)

arith_ops()