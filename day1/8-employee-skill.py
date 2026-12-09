employee_skills = ["python", "sql", "java"]

while True:

    print("=================")
    print("employee management")
    print("==================")
    print("1. display skill")
    print("2. insert skill")
    print("3. update skill")
    print("4. search skill")
    print("5. count skill")
    print("6. remove skill")
    print("7. sort skill")
    print("8. reverse skill")
    print("9. copy skill")
    print("10. clear skill")
    print("11. add skill")
    print("12. exit")

    choice = int(input("enter the choice"))
    if(choice==1):
        for skill in employee_skills:
            print(skill)

    elif(choice==2):
        i = int(input("enter the index to be insert"))
        skill = input("enter the new skill")
        employee_skills.insert(i, skill)

    elif(choice==3):
        i = int(input("enter the position to be update"))
        a = input("enter the value of the position")
        employee_skills[i]=a

    elif(choice==4):
        s = input("enter the value to be searched")

        for skill in employee_skills:
            if(skill == s):
                print("value is found")

    elif(choice==5):
        employee_skills.count

    elif(choice==6):
        s = input("enter the skill to be remove")
        for skill in employee_skills:
            if(s==skill):
                employee_skills.remove(s)

    elif(choice==7):
        employee_skills.sort

    elif(choice==8):
        employee_skills.reverse

    elif(choice==9):
        employee_skills_copy = employee_skills

    elif(choice==10):
        employee_skills.clear

    elif(choice==11):
        skill = input("enter the skill")
        employee_skills.append(skill)
    elif(choice==12):
        break

    print(employee_skills)



