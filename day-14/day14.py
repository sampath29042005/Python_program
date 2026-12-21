#tuples -> it is a sequence data type it is enclosed with "()"-round bracket
# ordered
# immutable
# iterable
# allow duplicates
# heterogeneous
# support nested objects
# mutable objects can chages
# Faster than list
# %%
t=(10,)
print(t)
print(type(t))
# %%
t = (10,20,'hi',89,90)
print(t)
t=(10,10,10,20)
print(t)
# %%
t=(10,20,30,40,50,60,70,80,90,100)
print(t)
print(t[0:4])
print(t[-1])
print(t[::-1])
print(t[:3])
print(t[:-3])
print(t[-3:])


# %%
t = tuple(input().split())
print(t)

# %%
t=(1,2,3)
print(t)
# %%
l=list(t)
print(l)
l.append(4)
print(l)
t = tuple(l)
print(t)
# %%
for i in t:
    print(i)
    print(i**2)


# %%
fruits = ("Apple", "Banana", "Cherry", "Date", "Blueberry")
print(fruits[0], fruits[-1])

# %%
nums8 = (10, 20, 30, 40, 50, 60, 70, 80)
print(nums8[2], nums8[4], nums8[6])

#%%
nums4 = (1, 2, 3, 4, 5, 6, 7, 8)
print(nums4[-4:])

#%%
# 
langs = ("Python", "Java", "C++", "JS", "Ruby", "Swift", "Go")
print(langs[2:6])

#%%
# 
products = ("Bread", "Milk", "Eggs", "Cheese", "Butter")
prod_list = list(products)
prod_list.extend(["Juice", "Yogurt"])
print(prod_list)

#%%
# 
nums6 = (10, 20, 30, 40, 50, 60)
temp_list = list(nums6)
temp_list[2] = 99
nums6 = tuple(temp_list)
print(nums6)

#%%
# 
nums10 = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
for n in nums10:
    if n % 2 == 0:
        print(n)

#%%
# 
