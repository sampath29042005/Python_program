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
#string methods
a = "I am learning python"
print(a.upper())
print(a.lower())
print(a.swapcase())
print(a.title())
print(a.capitalize()) 

# %%
#string functions
a = "iamlearningpython"
print(len(a))
print(max(a))
print(min(a)) 

# %%
#sorting string
a = "zyxawvuts"
b = sorted(a)
d = "".join(b)
print(d)
c = ""
for i in b:
    c += i
print(c)

# %%
#string stripping
a = "   i  am learning pyhton"
print(a)
a.strip()        #to remove extra spaces on both side
a.lstrip()       #to remove extra spaces on left side
a.rstrip()       #to remove extra spaces on right side

# %%
#string splitting
a,b = input().split()               #separating strings 
print(a,b)                          

a,b = map(int,input().split())      #separating integers
print(a,b)

# %%
#count of characters in a given string
a = "gnanasai"
print(len(a))
print(a.count("n"))
print(a.count("a"))


# %%
#replace method
a = "abcDefgD"
print(a)
a.replace("D","d")

# %%
#find method  -  position of a string
a = "abc DefgD"
a.find("e")

# %%
#startswith && endswith
a = "abc DefgD"
print(a.startswith("ba"))
print(a.endswith("gD"))


# %%
#islower && isupper
a = "adfvgbv"
print(a.islower())
b = "RFVREGETGz"
print(b.isupper())


# %%
#join
w = ["a","b"]
s = " ".join(w)
print(s)

# %%
#questions
#q1
a = input()
print(a.isalpha())

#%%
#q2
b = input()
print(b.isnumeric())

#%%
#q3
c = input()
print(c.isalnum())

#%%
#q4
d = input()

#%%
#q5
p = "   Python Programming     "
print(p.strip())

#%%
#q6
d = "   Data Analytics"
print(d.lstrip())

#%%



