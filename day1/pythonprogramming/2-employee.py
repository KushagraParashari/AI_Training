rating = int(input("enter theb employee rating : "))
year = int(input("enter the years of experience : "))
status = input("enter the project status : ")
salary = int(input("enter the salary"))
bonus = 0
if(rating == 5 and year >10 and status =="on time"):
    bonus = 0.3
    print("bonus is 30%")
elif(rating ==4 and year >7):
    bonus = 0.2
    print("bonus is 20%")
elif(rating==3 and status == "delayed"):
    bonus=0.05
    print("bonus is 5% : ")
else:
    bonus = 0
    print(" no bonus")
salary = salary + salary*bonus
print(f"the salary is {salary}")

