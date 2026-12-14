# %%
#strings
# it is used to ""or '' or (""" """) doc string
# operation of string
# concat(+):
# repeat(*):
# indexing:
# membership:
# slicing:
a="Data Analytics"
print(a[0:2])
print(a[-2:])
print(a[5:])
print(a[-4:])
print(a[2:8])
print(a[0:8:2])
print(a[0::2])
print(a[-1::-2])
print(a[::-1])
# %%
b="learning"
a="Data Analytics"
print(a+b)
print(a+" "+b)
print((b+" ")*3)
print("l"in b)
print("z" not in a)




# %%
# formatted string
# it is used to write the variable in curly bracket along with the string no need of again open and close
a=2
b= 3
print(f"sum of {a} and {b} is: {a+b}")
# %%
first_name = input()
last_name = input()
print(first_name+" "+last_name)

# %%
a=int(input())
b= int(input())
print(f"sum of {a} and {b} is: {a+b}")
# %%
s_name=input()
s_age=int(input())
s_percent= float(input())
print(f"name:{s_name} age:{s_age} percentage:{s_percent:.2%}")
# %%
b=input()
print((b+" ")*5)
# %%
c=input()
n = int(input())
print((c+" ")*n)
# %%
n 