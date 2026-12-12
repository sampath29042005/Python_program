# %%
year = int(input("year:"))
if year%4 == 0:
    print("It is a leap year",year)
elif year%400 == 0 and year%100 != 0:
    print("It is a leap year",year)
else:
    print("It is not a leap year",year)
# %%
