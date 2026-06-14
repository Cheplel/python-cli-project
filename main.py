import argparse
import os
from utils.helpers import load_db, save_db, completed_tasks

#Defining classes for User, Project, and Task to structure our data
class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email
        self.projects = []

class Project:
    def __init__(self, title, description, due_date):
        self.title = title.strip()
        self.description = description
        self.due_date = due_date
        self.tasks = []
        self.users = []

class Task:
    def __init__(self, title, status, assigned_to):
        self.title = title
        self.status = status
        self.assigned_to = assigned_to

def main():

#Choices for the user to interact with the CLI tool
    choice = 0
    print("Welcome to the project management tool!")
    print("Please select an option:")
    print("1. View users")
    print("2. Create user")
    print("3. View projects")
    print("4. Create project")
    print("5. View project tasks")
    print("6. Add task to project")
    print("7. Add project to user")
    print("8. View user projects")
    print("9. View completed tasks")
    print("10. Search project")
    print("11. Exit")
    while choice != 11:
        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("Invalid input — please enter a number between 1 and 11.")
            continue
        if choice == 1:
             print("Viewing users...")
             for i, user in enumerate(users):
                 print(f"Name: {user.name}, Email: {user.email}")

        elif choice == 2:
            print("Creating user...")
            name = input("Enter user name: ")
            email = input("Enter user email: ")
            user = User(name, email)
            users.append(user)
            print(f"User {user.name} created successfully!")
        elif choice == 3:
            print("Viewing projects...")
            for i, project in enumerate(projects):
                print(f"Project Title: {project.title}, Description: {project.description}, Due Date: {project.due_date}")
        elif choice == 4:
            print("Creating project...")
            title = input("Enter project title: ")
            description = input("Enter project description: ")
            due_date = input("Enter project due date: ")
            project = Project(title, description, due_date)
            projects.append(project)
            print(f"Project {project.title} created successfully!")
        elif choice == 5:
            print("Viewing project tasks...")
            project_title = input("Enter project title: ")
            target = project_title.strip().lower()
            for project in projects:
                if project.title.strip().lower() == target:
                    for task in project.tasks:
                        print(f"Task: {task.title}, Status: {task.status}, Assigned To: {task.assigned_to}")
                    break
            else:
                print("Project not found.")
        elif choice == 6:
            print("Adding task to project...")
            project_title = input("Enter project title: ")
            target = project_title.strip().lower()
            for project in projects:
                if project.title.strip().lower() == target:
                    task_title = input("Enter task title: ")
                    task_status = input("Enter task status: ")
                    task_assigned_to = input("Enter task assigned to: ")
                    task = Task(task_title, task_status, task_assigned_to)
                    project.tasks.append(task)
                    print(f"Task added to project {project.title} successfully!")
                    break
            else:
                print("Project not found.")
        elif choice == 7:
            print("Adding project to user...")
            user_email = input("Enter user email: ")
            for user in users:
                if user.email == user_email:
                    project_title = input("Enter project title: ")
                    target = project_title.strip().lower()
                    for project in projects:
                        if project.title.strip().lower() == target:
                            if project not in user.projects:
                                user.projects.append(project)
                            if user not in project.users:
                                project.users.append(user)
                            print(f"Project {project.title} added to user {user.name} successfully!")
                            break
                    else:
                        print("Project not found.")
                    break
            else:
                print("User not found.")
        elif choice == 8:
            print("Viewing user projects...")
            user_email = input("Enter user email: ")
            for user in users:
                if user.email == user_email:
                    if not user.projects:
                        print(f"User {user.name} has no projects.")
                    else:
                        for project in user.projects:
                            print(f"Project Title: {project.title}, Due Date: {project.due_date}")
                    break
            else:
                print("User not found.")
        elif choice == 9:
            print("Viewing completed tasks...")
            found_any = True
            for proj, task in completed_tasks(projects):
                print(f"Project: {proj.title} - Task: {task.title} (Assigned To: {task.assigned_to})")
                found_any = False
            if not found_any:
                print("These are the completed tasks found.")
        elif choice == 10:
            print("Searching for project...")
            project_title = input("Enter project title to search: ")
            target = project_title.strip().lower()
            for project in projects:
                if project.title.strip().lower() == target:
                    print(f"Project Title: {project.title}, Description: {project.description}, Due Date: {project.due_date}")
                    break
            else:
                print("Project not found.")
        elif choice == 11:
            print("Exiting...")
            print("Thank you for using the project management tool!")
            break
        else:
            print("Invalid choice. Please try again.")

    # User class is defined at module level

my_user = User("Tasha Doe", "tasha.doe@gmail.com")
users = [my_user]
my_user2 = User("Ladasha Smith", "ladasha.smith@gmail.com")
users.append(my_user2)
my_user3 = User("Mike Johnson", "mike.johnson@gmail.com")
users.append(my_user3)
my_user4 = User("North Brown", "north.brown@gmail.com")
users.append(my_user4)
my_user5 = User("Levi Davis", "levi.davis@gmail.com")
users.append(my_user5)

print("Users displayed successfully!")

# Project class is defined at module level

my_project = Project("Project meeting providers", "This is the first project.", "2024-12-31")
projects = [my_project]
my_project2 = Project("Buying materials Project ", "This is the second project.", "2025-01-31")
projects.append(my_project2)
my_project3 = Project("Project installation of cameras", "This is the third project.", "2025-02-28")
projects.append(my_project3)
my_project4 = Project("Project interior designing ", "This is the fourth project.", "2025-03-31")
projects.append(my_project4)
my_project5 = Project("Project customer services training ", "This is the fifth project.", "2025-04-30")
projects.append(my_project5)
my_project6 = Project("Project meeting clients", "This is the sixth project.", "2025-05-31")
projects.append(my_project6)
my_project7 = Project("Project Event planning", "This is the seventh project.", "2025-06-30")
projects.append(my_project7)
my_project8 = Project("Project final", "This is the eighth project.", "2025-07-31")
projects.append(my_project8)
print("Projects displayed successfully!")


# Task class is defined at module level

my_task = Task("Task 1", "In Progress", "Tasha Doe")
my_task2 = Task("Task 2", "Completed", "Tasha Doe") 
my_task3 = Task("Task 3", "In Progress", "Ladasha Smith")
my_task4 = Task("Task 4", "Not Started", "Ladasha Smith")
my_task5 = Task("Task 5", "In Progress", "Mike Johnson")
my_task6 = Task("Task 6", "Completed", "Mike Johnson")
my_task7 = Task("Task 7", "In Progress", "North Brown")
my_task8 = Task("Task 8", "Not Started", "Levi Davis")
my_task9 = Task("Task 9", "In Progress", "North Brown")
my_task10 = Task("Task 10", "Completed", "Levi Davis")
my_task11 = Task("Task 11", "Completed", "Tasha Doe")
my_task12 = Task("Task 12", "Not Started", "Ladasha Smith")
my_task13 = Task("Task 13", "In Progress", "Mike Johnson")

print("Tasks created successfully!")

# Assign tasks to projects (use extend so we don't rebind project variables)
my_project.tasks.extend([my_task, my_task11])
my_project2.tasks.extend([my_task3])
my_project3.tasks.extend([my_task5, my_task13])
my_project4.tasks.extend([my_task7, my_task9])
my_project5.tasks.extend([my_task8, my_task10])
my_project6.tasks.extend([my_task2])
my_project7.tasks.extend([my_task4, my_task12])
my_project8.tasks.extend([my_task6])
print("Tasks assigned to projects successfully!")

# Optional: show tasks per project for verification
for project in projects:
    print(f"\nProject: {project.title} (Due: {project.due_date})")
    if not project.tasks:
        print("  No tasks assigned.")
    else:
        for task in project.tasks:
            print(f"  - {task.title} | Status: {task.status} | Assigned To: {task.assigned_to}")


db = load_db()
users = []
projects = []
if db:
    # load users
    for u in db.get("users", []):
        users.append(User(u.get("name"), u.get("email", "")))
    # load projects
    for p in db.get("projects", []):
        proj = Project(p.get("title"), p.get("description", ""), p.get("due_date", ""))
        projects.append(proj)
    # load tasks and attach to projects
    for t in db.get("tasks", []):
        task = Task(t.get("title"), t.get("status", ""), t.get("assigned_to", ""))
        proj_title = t.get("project", "")
        for proj in projects:
            if proj.title.strip().lower() == proj_title.strip().lower():
                proj.tasks.append(task)
                break
    # attach users to projects (by name)
    for p in db.get("projects", []):
        title = p.get("title", "")
        users_list = p.get("users", [])
        for proj in projects:
            if proj.title.strip().lower() == title.strip().lower():
                for uname in users_list:
                    for u in users:
                        if u.name.strip().lower() == uname.strip().lower():
                            proj.users.append(u)
                            if proj not in u.projects:
                                u.projects.append(proj)
                            break
                break
    print("Loaded database from data/database.json")
else:
    # fallback: create sample data and save to DB
    my_user = User("Tasha Doe", "tasha.doe@gmail.com")
    users = [my_user]
    my_user2 = User("Ladasha Smith", "ladasha.smith@gmail.com")
    users.append(my_user2)
    my_user3 = User("Mike Johnson", "mike.johnson@gmail.com")
    users.append(my_user3)
    my_user4 = User("North Brown", "north.brown@gmail.com")
    users.append(my_user4)
    my_user5 = User("Levi Davis", "levi.davis@gmail.com")
    users.append(my_user5)

    my_project = Project("Project meeting providers", "This is the first project.", "2024-12-31")
    projects = [my_project]
    my_project2 = Project("Buying materials Project", "This is the second project.", "2025-01-31")
    projects.append(my_project2)
    my_project3 = Project("Project installation of cameras", "This is the third project.", "2025-02-28")
    projects.append(my_project3)
    my_project4 = Project("Project interior designing", "This is the fourth project.", "2025-03-31")
    projects.append(my_project4)
    my_project5 = Project("Project customer services training", "This is the fifth project.", "2025-04-30")
    projects.append(my_project5)
    my_project6 = Project("Project meeting clients", "This is the sixth project.", "2025-05-31")
    projects.append(my_project6)
    my_project7 = Project("Project Event planning", "This is the seventh project.", "2025-06-30")
    projects.append(my_project7)
    my_project8 = Project("Project final", "This is the eighth project.", "2025-07-31")
    projects.append(my_project8)

    my_task = Task("Task 1", "In Progress", "Tasha Doe")
    my_task2 = Task("Task 2", "Completed", "Tasha Doe")
    my_task3 = Task("Task 3", "In Progress", "Ladasha Smith")
    my_task4 = Task("Task 4", "Not Started", "Ladasha Smith")
    my_task5 = Task("Task 5", "In Progress", "Mike Johnson")
    my_task6 = Task("Task 6", "Completed", "Mike Johnson")
    my_task7 = Task("Task 7", "In Progress", "North Brown")
    my_task8 = Task("Task 8", "Not Started", "Levi Davis")
    my_task9 = Task("Task 9", "In Progress", "North Brown")
    my_task10 = Task("Task 10", "Completed", "Levi Davis")
    my_task11 = Task("Task 11", "Completed", "Tasha Doe")
    my_task12 = Task("Task 12", "Not Started", "Ladasha Smith")
    my_task13 = Task("Task 13", "In Progress", "Mike Johnson")

    # Assign tasks to projects
    my_project.tasks.extend([my_task, my_task11])
    my_project2.tasks.extend([my_task3])
    my_project3.tasks.extend([my_task5, my_task13])
    my_project4.tasks.extend([my_task7, my_task9])
    my_project5.tasks.extend([my_task8, my_task10])
    my_project6.tasks.extend([my_task2])
    my_project7.tasks.extend([my_task4, my_task12])
    my_project8.tasks.extend([my_task6])

    # attach some users to projects
    users[0].projects.extend([my_project, my_project6])
    my_project.users.append(users[0])
    my_project6.users.append(users[0])
    users[1].projects.extend([my_project2, my_project7])
    my_project2.users.append(users[1])
    my_project7.users.append(users[1])
    users[2].projects.extend([my_project3, my_project8])
    my_project3.users.append(users[2])
    my_project8.users.append(users[2])
    users[3].projects.append(my_project4)
    my_project4.users.append(users[3])
    users[4].projects.append(my_project5)
    my_project5.users.append(users[4])

    # persist sample to DB
    db_out = {"users": [], "projects": [], "tasks": []}
    for u in users:
        db_out["users"].append({"name": u.name, "email": u.email})
    for p in projects:
        db_out["projects"].append({"title": p.title, "description": p.description, "due_date": p.due_date, "users": [u.name for u in p.users]})
    for p in projects:
        for t in p.tasks:
            db_out["tasks"].append({"title": t.title, "status": t.status, "assigned_to": t.assigned_to, "project": p.title})
    save_db(db_out)
    print("Wrote sample database to data/database.json")










if __name__ == "__main__":
    main()

