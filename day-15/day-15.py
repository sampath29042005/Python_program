"""
Sets - it is unordered set of elements 
Properties-
unordered
mutable
iterable
unique elements
hetrogeneous
dynamic size
support nested immutable objects
mutable objects not allowed
"""
#%%
s={1,1,2,3,4,4,5,6,7}
print(s)

# %%
s = set(map(int,input().split()))
print(s)
# %%
s = {1,2,3,'hi',1,0,True,2.345,False}
print(s)
s.add(12)
print(s)
s.update([20,34,56,23,45,65])
print(s)




# %%
s.discard(20)
print(s)


# %%
s.remove(20)
print(s)

# %%
s.pop()
print(s)

# %%
s.clear()
print(s)

# %%
s1 = {1,2,3,4,5,6,7,8,7,4,1}
s2 = {9,10,11,7,8,12,34,23,45,6,7,8,9,23}
print("union of s1 and s2:",s1|s2)
print("intersection of s1 and s2:",s1&s2)
print("Difference of s1 and s2:",s1-s2)
print("S-Difference of s1 and s2:",s1^s2)


# %%
# Upadating element in set - 1st way
s={1,2,3}
s1 = set()
for i in s:
    if i != 2:
        s1.add(i)
s1.add(0)
print(s1)

# %%
# Upadating element in set - 2nd way
s={1,2,3}
s.remove(2)
s.add(0)
print(s)
# %%
s = {1,2,3,4,5,6,7,8,9}
s1 = {2,3,4}
s2 = {2,3}
print(s1.issubset(s))
print(s.issuperset(s1))
print(s2.issubset(s1))

# %%
data = frozenset({10,20,30})
print(data)
# %%
s = {1,2,3,4,5,6,7,8}
print(s)
print(len(s))

# %%
s={4,3,1,2,6,5}
print(s)
print(sorted(s))
# %%
l = [1,1,2,3,3,4,5,5,6,7,7,7,8,9,0,2]
s = set(l)
print(s)
# %%
s1 = {1,2,3,4,5}
s2 = {10,11,12,13,14}
print(s1|s2)
# %%
s1 = {1,2,3,4,5}
s2 = {4,5,6,7,8}
print(s1&s2)
# %%
 