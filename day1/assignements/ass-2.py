organisation = {
    "employees":{
        "E101":{
            "name":"amit",
            "skills":["pyhton", "sql"],
            "projects":{
                "p1":{"hours":120 , "rating":4.5},
                "p2":{"hours":60 , "rating":4.0}
            }
        }
    },


    "projects":{
        "p1":{"name":"ai platform", "budget":500000},
        "p2":{"name":"data migration", "budget":200000}
    }
}

def add_employee(emp_id, name , skills):
    employees = organisation["employees"]
    if emp_id in employees:
        print("employee already exists")
        return

    unique_skills = list(dict.fromkeys(skills))
    employees[emp_id]={
        "name": name,
        "skills": unique_skills,
        "projects":{}
    }
    print("employee added successfully")

def update_skills(emp_id , new_skills):
    employee = organisation["employees"].get(emp_id)

    if employee is None:
        print("invalid employee id")
        return

    for skill in new_skills:
        if skill not in employee["skills"]:
            employee["skills"].append(skill)

    print("skills upadted sucessfully")
    print("current skills:", employee["skills"])

def assign_project(emp_id, project_id,  hours , rating):
    employee = organisation["employees"].get(emp_id)
    if employee is None:
        print("invalid employee id")
        return
    if project_id not in organisation["projects"]:
        print("invalid project id")
        return
    try:
        hours = float(hours)
        rating = float(rating)

        if hours <=0:
            raise ValueError("hours must be greater than 0")
        if not 0<= rating <=5:
            raise ValueError("rating must be between 0 to 5")
        employee["projects"][project_id]={
            "hours":hours,
            "rating":rating
        }
        print("priject assign/updated successfully")
    except (ValueError, TypeError) as e:
        print("invalid input :", e)


def performance_score(emp_id):
    employee = organisation["employees"].get(emp_id)
    if employee is None:
        print("invalid employee id")
        return None
    projects = employee.get("projects", {})

    total_hours = sum(
        project["hours"] for project in projects.values()
    )

    weighted_score = sum(
        project["hours"]*project["rating"]
        for project in projects.values()
    )

    if total_hours ==0:
        return 0

    return weighted_score / total_hours


def find_top_performer():
    employees = organisation["employees"]
    scores = {
        emp_id: performance_score(emp_id)
        for emp_id in employees
        if performance_score(emp_id) is not None and employees[emp_id].get("projects")
    }

    if not scores:
        print("no employee has project assigned")
        return

    top_id = max(scores , key=scores.get)
    top_name = employees[top_id]["name"]

    print("top performer")
    print(f"{top_id} ({top_name})->Score: {scores[top_id]:.2f}")

def search_by_skills(required_skills):
    employees = organisation["employees"]

    result=[]
    for emp_id, employees in employees.items():
        employee_skills = employees.get("skills",[])
        projects = employees.get("projects", {})

        if all(skill in employee_skills for skill in required_skills):
            if len(projects)>=1:
                result.append(emp_id)

    print("employees with skills" , required_skills,":")
    if result:
        print(",".join(result))
    else:
        print("no matching employee exists")

def project_utilization_report():
    projects = organisation["projects"]
    employees = organisation["employees"]
    for project_id , project_info in projects.items():
        total_hours = 0
        total_rating =0
        employee_count =0
        for emp_id , employee in employees.items():
            assignment = employee.get("projects", {}).get(project_id)

            if assignment is not None:
                total_hours+= assignment["hours"]
                total_rating+= assignment["rating"]
                employee_count+=1

        avg_rating=(
            total_rating / employee_count
            if employee_count>0 else 0
        ) 

        print(f"project id:{project_id}")
        print("project name : ", project_info["name"])
        print("total hours:", total_hours)
        print("employee assigned:", employee_count)
        print("average rating:", round(avg_rating, 2))

def display_employees():

    for emp_id, employee in organisation["employees"].items():
        print("employee id :", emp_id)
        print("name :", employee["name"])
        print("skill :", employee["skills"])
        print("projects : ", employee["projects"])

        score = performance_score(emp_id)

        if score is not None:
            print("performance score :", round(score , 2))

add_employee("e1000", "karan", ["python", "sql"])

assign_project("e1000", "p1", 90, 2.0)

score = performance_score("e1000")

find_top_performer()

search_by_skills(["python", "sql"])

project_utilization_report()

display_employees()
