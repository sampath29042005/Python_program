"""
Dictionaries - 
it used to store data in key value pair 
it can be represented with {} and dict()

Properties-
ordered
mutable
indexed by key
iterable
Unique keys
Duplicate values are allowed

"""
#%%
d = {}
print(d)
print(type(d))

#%%
d1 = eval(input())
print(d1)
# %%
s ={"id":101,"name":"ravi","course":"python"}
print(s)
print(s["id"])
print(s["course"])
print(len(s))
print(max(s))
print(min(s))
s3 = s.copy()
print(s3)
#%%
for i in s:
    print(i)
for i,j in s.items():
    print(f'{i}:{j}')
# %%
s["id"]=102
print(s)
s["city"]="vizag"
print(s)

# %%
del s["city"]
print(s)

# %%
print(s.get("name"))
print(s.keys())
print(s.values())
print(s.items())
# %%

s.pop("id")
print(s)

# %%
s.popitem()
print(s)

# %%
s.clear()
print(s)

# %%
# Nested dict
s ={
    "s1":{"name":"ravi","age":25},"s2":{"name":"Teja","age":21}
}
print(s)
print(s["s1"]["name"])
# %%
d = eval(input())
print(d)
print(len(d))
# %%
d = eval(input())
print(d)
print(d.keys())

# %%
d = eval(input())
print(d)
print(d.values())