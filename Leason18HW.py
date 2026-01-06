try:
    age=int(input("enter your age:"))
    print(age)
except ValueError:
    print("age you entered is wrong")


if age%2==0:
    print("it is an even age")
else:
    print("it is an odd age")