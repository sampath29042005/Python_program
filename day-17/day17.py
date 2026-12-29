 # create list of 5 fruints and perform all methods
 # wap  for number  prime or not 
 # create user difined dict emp updated sal as 60000 and the after remove the address
 # find the second highest of the list 
 #%%
l=["apple","banana","cherry","grapes","berry"]
print(l)
l.append("orange")
print(l)
l.insert(0,"blueberry")
print(l)
l.extend(["pineapple","papaya"])
print(l)

#%%
print(l)
print(l[-2:])
print(l[-2:])
print(l[2:-2])
print(l[-2:])
print(l[0::2])

#%%
l.sort()
print(l)
l.reverse()
print(l)
print(len(l))
print(l.count("banana"))
print(max(l))
print(min(l))

# %%
l.pop()
print(l)
l.remove("orange")
print(l)
#%%
l.clear()
print(l)

#%%
emp = {"emp_id":101,"emp_n":"bob","emp_sal":25000,"address":"vskp"}
print(emp)
emp["emp_sal"]= 60000
print(emp)
emp.popitem()
print(emp)

# %%
n=int(input())
print(n)
for i in range(2,n):
    if n%i==0:
        print("not a prime")
        break
else:
 print("it is prime")

# %%
