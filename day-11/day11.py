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
print(l)
sum = 0
for i in l:
    sum += i
    
print(sum)

# %%
# list , set count 
l = list(map(int,input().split()))
print(l)
count = 0
for i in l:
    count += 1
print(count)
#%%
s = set(map(int,input().split()))
print(s)
count = 0
for i in s:
    count += 1
print(count)


# %%
# count of even in the list 
l = list(map(int,input().split()))
print(l)
count = 0
for i in l:
    if i % 2 == 0:
        count += 1
print(count)

# %%
# find the number of digits in a given number
n = int(input())
print(n)
count = 0
for i in str(n):
    count += 1
print(count)
# %%
# While loop
# it executes until the condition is fails
# it is used to repeat the task as long as condition is true
# syntax: we should give starting point and condition and increment/decrement 
# while condition:
#   statement
i=1
while i<=5:
   print(i)
   i += 1


# %%
i=5
while i<= 5 and i>0:
   print(i)
   i -= 1
# %%
i=20
while i<= 40:
   print(i)
   i += 2
# %%
i=59
while i>= 40:
   print(i)
   i -= 2
# %%
# take us_na and pwd allow the gmail login and if not then deny it 
us_na1 = "sampath"
pwd1 = "123456"
while True:
 usna2 = input("Enter username: ")
 pwd2 = input("Enter password: ")
 if us_na1 == usna2 and pwd1 == pwd2:
    print("login success")
    break
 elif us_na1 != usna2 and pwd1 == pwd2:
    print("username is incorrect")
 elif us_na1 == usna2 and pwd1 != pwd2:
    print("password is incorrect")
 elif us_na1 != usna2 and pwd1 != pwd2:
    print("invalid credentials")
 else:
    print("login failed")
# %%
us_na1 = "sampath"
pwd1 = "123456"
usna2 = input("Enter username: ")
pwd2 = input("Enter password: ")

if us_na1 == usna2 and pwd1 == pwd2:
   print("login success")
elif us_na1 != usna2 and pwd1 == pwd2:
   print("username is incorrect")
elif us_na1 == usna2 and pwd1 != pwd2:
   print("password is incorrect")
elif us_na1 != usna2 and pwd1 != pwd2:
   print("invalid credentials")
else:
   print("login failed")

# %%
pin = "1234"
i=0
while i <3:
    p =input("enter pin")
    if p==pin:
        print("access granted")
        break
    else:
        print("invaild pin")
    i += 1
else:
 print("Blocked")
# %%
pwd = "12345"
i = 0
while i <5:
    p =input("enter pwd")
    if p==pwd:
        print("access granted")
        break
    else:
        print("invaild pwd")
    i += 1
else:
 print("Phone Locked")
# %%
bill = 0
while True:
   p_price= int(input())
   if p_price!= 0:
      bill += p_price
   else:
      break
print(bill)
# %%
bill = 0
while True:
   p_name = input()
   p_price= int(input())
   if p_price == 0:
    print("thank you for the shoping ur bill is:",bill)
    break
   else:
    bill += p_price

else:
  print("thank you for the shoping ur total bill is:",bill)

# %%
i = 0
while i < 6:
   i += 1
   if i == 5:
      continue
   print(i)
   

# %%
i = 0
while i <= 20 :
   i += 1
   if i == 13:
      break
   print(i)
# %%
sum = 0
while True:
   num = int(input())
   if num != 0:
      sum += num
   else:
      break
print(sum)
# %%
pwd = "12345"
i = 0
while i <3:
    p =input("enter pwd")
    if p==pwd:
        print("access granted")
        break
    else:
        print("invaild pwd")
    i += 1
else:
 print("Locked")

# %%
i = 0
while i <= 50:
   if i%5 == 0 and i%7 == 0:
      break
   else:
      print(i)
      i += 1
      
# %%
