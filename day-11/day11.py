# control statements
# for loop
# it is numerical loop .which is used when you know the number of iterations(start,stop(n+1),step)
# for loop is used in two ways
# for i in range(start,stop,step): for numerical and interval
# for i in : it is used for iterating over a sequence (list, tuple, dictionary, set, string) 
#%%
for i in range(1,10,1):
    print(i)
# %%
for i in range(1,11,1):
    print(i)
# %%
for i in range(2,11,2):
    print(i)

# %%
for i in range(1,11,2):
    print(i)
# %%
for i in range(90,111,1):
    print(i)
# %%
for i in range(11,21,1):
    print(i*2)
# %%
#wap to print cubes of a from 1 to n
n = int(input())
for i in range(1,n+1):
    print(i**3)
# %%
sum = 0
for i in range(1,6):
    sum += i
print(sum)
# %%
sum = 0
n = int(input())
print(n)
for i in range(1,n+1):
    sum += i
print(sum)
# %%
fact = 1
n = int(input())
print(n)
for i in range(1,n+1):
    fact *= i
print("factorial of :",fact)
# %%
# wap take a list [1to5] print in loop
l = [1,2,3,4,5]
for i in l:
    print(i)

# %%
sum = 0
n = int(input())
print(n)
for i in range(2,n+1,2):
    sum += i
print(sum)
# %%
sum = 0
n = int(input())
print(n)
for i in range(1,n+1,2):
    sum += i
print(sum)
# %%
n = int(input())
print(n)
prod = 1
for i in range(1, n + 1):
    prod *= i
print(prod)

# %%
n = int(input())
print(n)
fact = 1
for i in range(1, n + 1):
    fact *= i
print(fact)
# %%
n = int(input())
print(n)
sum = 0
for i in range(1, n + 1):
    sum += i ** 2
print(sum)
# %%
n = int(input("Enter number table you want:"))
print(n)
m= int(input("Range of the table:"))
for i in range(1, m+1):
    print(n,"*",i,"=",n*i)
# %%
n = int(input())
print(n)
sum = 0
for i in range(1, n + 1):
    sum += i
avg = sum // n
print("The avg of",n,avg)
# %%
n = int(input())
print(n)
sum = 0
for i in range(5, n + 1, 5):
    sum += i
print(sum)
# %%
n = int(input())
print(n)
sum = 0
for i in range(1,n + 1):
    if i%5==0:
     sum += i
print(sum)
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
# wap to find the count of ovels in string
s = input()
print(s)
count = 0
for i in s:
    if i in "aeiouAEIOU":
        count = count + 1
print(count)

# %%
# wap to no of consonet in given string
s = input()
print(s)
count = 0
for i in s:
    if i not in "aeiouAEIOU":
        count = count + 1
print(count)
# %%
l = list(map(int,input().split()))
sum = 0
for i in l:
    sum += i
    
print(sum)

# %%
# list , set count 
l = list(map(int,input().split()))
count = 0
for i in l:
    count += 1
print(count)
#%%



# %%
# count of even in the list 

# %%
# find the number of digits in a given number