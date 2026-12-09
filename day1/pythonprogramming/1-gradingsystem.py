marks=int(input("enter the marks : "))
if(marks<0 or marks>100):
    print(f"failed as marks is {marks} ")
elif(marks >=0 and marks <40):
    print("invalid mark")
elif(marks <60):
    print(f"grade is C {marks}")
elif(marks <80):
    print(f"grade is B {marks}")
elif(marks <90):
    print(f"grade is A {marks}")
else:
    print(f"grade is A+ {marks}")




    