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
def greet(name):
    print(f"Hi Myself {name}")
greet('a')

#%%
def greet():
    return "Hi" 
greet()

#%%
def greet(name):
    return "Hi Myself",name
greet('a')

#%%
def greet():
    print("Hi Myself")
greet()

#create a function ar op result in 4 way`` 