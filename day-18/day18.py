#%%
n = int(input("Enter a number: "))
d = str(n)
power = len(d)

total = sum(int(i) ** power for i in d)

if total == n:
    print(f"{n} is an Armstrong number!")
else:
    print(f"{n} is not an Armstrong number.")
#%%
#wap to check a number is prefect number or not 
n = int(input())
sum = 0
for i in range(1,n):
    if n%i==0:
        sum += i
if sum == n :
    print(f"The number {n} is a perfect number")
else:
    print(f"The number {n} is not a perfect number")

# %%
# find the second hights num in list
l1 = list(map(int,input().split()))
l = list(set(l1))
l.sort()
print(l)
print(l[-2])
# %%
# wap to count the no of digits in given num
n = int(input())
k = str(n)
print(n)
print(int(len(k)))

# %%
# wap for find armstrog number
n = int(input())
sum = 0
a = str(n)
l = len(a)
for i in a:
 sum = sum + (int(i)**l)
print(sum)
if sum == n:
    print("arm")
else:
    print("not arm")

# %%
u = int(input())
bill = 0
if u >= 100:
    bill = u*2
elif u > 100 and u <= 200:
    bill = (100*2)+(u-100)*3
elif u > 200 and u <= 400:
    bill = (100*2)+(100*3)+(u-200)*5
else:
    bill = (100*2) + (100*3) + (200*5) + (u-400)*7
if bill > 2000:
    bill = bill + (bill*0.10)
    print(bill)
else:
    print(bill)

# %%
# wap to check number is perfect sq or not
# import math 
# num = int(input())
# root = math.sqrt(num)

# if root == int(root):
#     print("It's a perfect square!")
# else:
#     print("Not a perfect square.")

#%%
# wap to check number strong num or not 

#%%
# wap automorfic num or not 
