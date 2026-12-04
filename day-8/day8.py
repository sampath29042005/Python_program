"""
eval - it used take all types datatypes
"""
#%%
a = input()
print(a)

#%%
b=int(input())
print(b)
c = float(input())
print(c)

#%%
l1 = list(input().split())
print(l1)
l2 = list(map(float,input().split()))
print(l2)

#%%
t = tuple(input())
t1 = tuple(map(float,input().split()))
print(t)
print(t1)
print(type(t))
# %%
s = set(map(int,input("enter ur input:").split()))
print(s)
# %%
# dict input
data = eval(input("enter dictionary:"))
print(data)
print(type(data))
# %%
p1 = input()
print(p1)
print(type(p1))
# %%
age = int(input())
print(age)
print(type(age))
# %%
p_p = float(input())
print(p_p)
print(type(p_p))
# %%
marks = list(map(float,input().split()))
print(marks)
print(type(marks))

#%%
citys = tuple(input().split())
print(citys)
print(type(citys))

#%%
set = set(map(float,input().split()))
print(set)
print(type(set))

#%%
details = eval(input())
print(details)
print(type(details))

#%%
a,b,c=input("enter the three inputs:").split()
n1=int(a)
n2=int(b)
d1=float(c)
print({n1},{type(a)},{n2},{type(n2)},{d1},{type(d1)})
# %%
p_b = eval(input())
print(p_b)
print(type(p_b))