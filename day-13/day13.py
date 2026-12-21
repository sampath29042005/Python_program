"""
list:
it is defined and represent with '[]'
it is follow the index(order)
it accpects duplicate values
list can contain another list within it
"""
#%%
# list methods
l =['hi',2,2.5,2,3,4,5,6,7,8,9]
print(l)
print(l[-2:])
print(l[-2:])
print(l[2:-2])
print(l[-2:])
print(l[0::2])



# %%
l=[9,8,7,4,6,3,5,1,2]
print(l)
l.sort()
print(l)
l.reverse()
print(l)
print(len(l))
print(l.count(3))

# %%
l=[1,3,4,5,6]
print(l)
l.append(7)
print(l)
l.insert(1,2)
print(l)
l.extend([8,9,10])
print(l)

# %%
l.pop()
print(l)
l.remove(7)
print(l)

# %%
l.clear()
print(l)


# %%
l=[1,2,3,4,5,6,7,8,9,3,3,3,3]
del l[0::2]
print(l)

# %%
s=input()
t=s[::-1]
if s == t:
    print(f"the word {s} is palindrome")
else:
     print(f"the word {s} is not palindrome")
# %%
s1=input()
s2=input()
if len(s1)==len(s2):
     if sorted(s1)==sorted(s2):
          print(f"The both {s1} and {s2} words are equal letter.So it is anagram")
     else:
          print(f"The both {s1} and {s2} words are equal letter but the not same letters.So it is not anagram")
else:
     print(f"The both words length {s1} and {s2} are not equal")
     
# %%
s="aaaabbbcccddeefhgtjk"
s1=""
for i in s:
     if s.count(i)<=1:
          s1=s1+i
print(s1)

# %%
s="gnanu"
s1=""
for i in s:
     if i not in s1:
          s1 = s1+i
print(s1)
# %%
#Practice programs
#1
students = ["Ravi", "Priya", "Arjun", "Sneha", "Kiran"]
students.append("Rahul")
print(students)
#2
students.extend(["Amit", "Neha", "Rohan"])
print(students)
#3
students.insert(1, "Divya")
print(students)

#%%
#4
products = ["Laptop", "Mouse", "Keyboard", "Monitor"]
products.insert(2, "Printer")
print(products)

#%%
# 5
students = ["Ravi", "Priya", "Arjun", "Sneha", "Kiran"]
students.remove("Arjun")
print(students)
# 6
students.pop()
print(students)
# 7
students.pop(1)
print(students)
# 8
products.clear()
print(products)

#%%
# 9
students = ["Ravi", "Priya", "Arjun", "Sneha", "Kiran"]
print(len(students))

#%%
# 10
products = ["Laptop", "Mouse", "Keyboard", "Monitor"]
print(len(products))

#%%
# 11
marks = [85, 90, 75, 90, 65]
print(marks.count(90))

#%%
# 12
numbers = [10, 20, 30, 40, 50]
print(numbers.count(20))

#%%
#13
numbers = [10, 20, 30, 40, 50]
numbers.append(60)
print(numbers)
print(len(numbers))

#%%
# 14
numbers = [10, 20, 30, 40, 50]
numbers.remove(30)
print(len(numbers))

#%%
# 15
cart = ["Mobile", "Laptop", "Mobile", "Tablet", "Mobile"]
print(cart.count("Mobile"))

#%%
# 16
emp_ids = [101, 102, 103, 102, 104, 102]
print(emp_ids.count(102))

#%%
# 17
students = ["Ravi", "Priya", "Ravi", "Arjun", "Ravi"]
print(students)
students.remove("Ravi")
print(students)
# %%
# 18
cart = []
items = ["Laptop", "Mouse", "Keyboard", "Monitor", "Printer"]
for item in items:
    cart.append(item)
    print(cart)
    print(len(cart))

#%%
# 19
employees = [101, 102, 103, 104, 105]
if 105 in employees:
    employees.remove(105)
print(employees)


#%%
# 20
products = ["Laptop", "Mouse", "Keyboard", "Monitor"]
products.extend(["Printer", "Scanner"])
print(products)
products.remove("Mouse")
print(products)
print(len(products))


#%%
#remove duplicalte element in list-1
num = [1,2,3,4,9,5,6,7,8,9,3,1,4,5,3]
print(num)
s = set(num)
print(s)
l = list(s)
print(l)

# %%
#remove duplicalte element in list-2
l1=[1,3,4,2,5,3,4,1,5,6,7,8,9]
l2=[]
for i in l1:
     if l1.count(i)==1:
          l2.append(i)
print(l2)
# %%
# take int list check 9 is present in list or not 
num = [1,2,3,4,9,5,6,7,8,9]
print(num)
for i in num:
     if i==9:
          print("9 is present")
          break
     else:
          print("9 is not present")
# %%
# print frequency of the list 
l3=[1,1,1,2,2,3,3,3,3,4,4,4,5,5,6,7,8,4,3,9,0]
for i in l3:
 print(l3.count(i))


# %%
#create a list with an integers print the sumof(sq and cube )
l4=[1,2,3,4,5,6,7,8,9,10]
l5=[]
for i in l4:
     sq = i**2
     cube= i**3
     sum = sq + cube
     l5.append(sum)
print(l5)
# %%
#Strings programs
# 3. Print the first and last characters.
s0 =input()
n=int(input())
l=s0[0::n]
print(l)
# %%
# 4. Reverse a given string.
s1=input()
l = len(s1)
p=''
for i in range(l-1,-1,-1):
     p += s1[i]
print(p)

# %%
# 5. Convert a string into uppercase and lowercase.
s2 = "Python"
print(s2.upper())
print(s2.lower())

# %%
# 6. Count the number of vowels in a string.
s3 = input()
print(s3)
count = 0
for i in s3:
    if i in "aeiouAEIOU":
        count = count + 1
print(count)

# %%
# 7. Count the number of spaces in a string.
s4 = input()
print(s4)
print(s4.count(" "))
# %%
# 8. Count the number of digits in a string.
s5 = input()
print(s5)
count = 0
for i in s5:
    if i in "1234567890":
        count = count + 1
print(count)
# %%
# 9. Check whether a given word is a palindrome.
s6=input()
l = len(s6)
p=''
for i in range(l-1,-1,-1):
     p += s6[i]
     if s6==p:
          print(f"the word {s6} is palindrome")
          break
else:
 print(f"the word {s6} is not palindrome")


# %%
# 10. Count the occurrences of a given character.
s7 = input()
ch = input()
print(s7.count(ch))

# %%
# 11. Remove all spaces from a string.
s8 = "Hello World Python"
print(s8.replace(" ", ""))

# %%
# 12. Count the number of words in a sentence.
s9 = "Python is easy to learn"
print(len(s9.split()))

# %%
# 13. Find the frequency of each character.
s10 = "banana"
for i in s10:
    print(s10.count(i))

#%%
# 14. Find the largest word in a sentence.
s = "Python is a powerful programming language"
w = s.split()

l_w = ""

for i in w:
    if len(i) > len(l_w):
        l_w = i

print(l_w)

#%%
# 15. Remove duplicate characters from a string while preserving order.
s11 = input()
s12 = ""
for i in s11:
    if i not in s12:
        s12 += i
print(s12)

# %%
# 16. Check whether two strings are anagrams.
s13 = input()
s14 = input()
if sorted(s1) == sorted(s2):
    print("Anagrams")
else:
    print("Not anagrams")

#%%
# 17. Replace all vowels with *.
s = "Hello World"
vowels = "aeiouAEIOU"
result = ""

for i in s:
    if i in vowels:
        result += "*"
    else:
        result += i

print(result)


#%%
s = "Hello World"
upper = 0
lower = 0

for i in s:
    if i.isupper():
        upper += 1
    elif i.islower():
        lower += 1

print("Uppercase:", upper)
print("Lowercase:", lower)

#%%
s = "swiss"

for i in range(len(s)):
    is_repeat = False
    for j in range(len(s)):
        if i != j and s[i] == s[j]:
            is_repeat = True
            break
    if not is_repeat:
        print(s[i])
        break
#%%
# TCS Questions
nums = [10, 20, 4, 45, 99, 99]

largest = None
second = None

for num in nums:
    if largest is None or num > largest:
        second = largest
        largest = num
    elif num != largest and (second is None or num > second):
        second = num

print(second)

#%%
nums = [1, 2, 2, 3, 4, 3, 5]
unique = []

for num in nums:
    if num not in unique:
        unique.append(num)

print(unique)
#%%
nums = [1, 2, 2, 3, 1, 4, 2]
freq = {}

for num in nums:
    if num in freq:
        freq[num] += 1
    else:
        freq[num] = 1

print(freq)

#%%
nums = [1, 2, 4, 5, 6]
n = len(nums) + 1

for i in range(1, n + 1):
    if i not in nums:
        print(i)
        break
