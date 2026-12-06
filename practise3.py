import os
def display(filename):
    with open(f"{filename}", "r") as file:
        print(file.read())

def ask_task():
    tasks = ["Create", "Add", "Remove", "Edit"]
    for i, tasks in enumerate(tasks, start= 1):
        print(f"{i}. {tasks}")

def create(filename):
    try: 
        with open(f"{filename}", "x") as file:
            print(f"{filename} has been created successfully!")

    except FileExistsError:
        print("The file already exists")
        
def add(filename,new_id,new_name,new_age,new_course):
    with open(f"{filename}", "a") as file:
        file.write(f"ID: {new_id}\n")
        file.write(f"Name: {new_name}\n")
        file.write(f"Age: {new_age}\n")
        file.write(f"Course: {new_course}\n")


def remove(filename):
    student_id = input("Enter the ID of the student to remove: ")

    with open(filename, "r") as file:
        lines = file.readlines()

    students = []

    for i in range(0, len(lines), 4):
        student = lines[i:i+4]

        if student[0].strip().casefold() != f"ID: {student_id}".casefold():
            students.extend(student)

    with open(filename, "w") as file:
        file.writelines(students)

    print(f"{student_id} has been removed successfully!")



print("Welcome to the Student Management System")
ask_task()

task= input("What do you want to do: ").lower()
if task == "create":
    filename= input("Name the file: ")
    create(filename)

elif task == "add":
    filename = input("What file do you want to append: ").lower()
    if os.path.exists(filename):
        student_id = input("Id: GCTU")
        name = input("Name: ")
        age = input("Age: ")
        course = input("Course: ")
        add(filename,student_id, name,age,course)
    else:
        print("File does not exist!")


elif task == "remove":
    filename = input("What file do you want to edit: ").lower()
    print(f"You have opted to remove a student from {filename}...\nSelect who you want to remove")
    display(filename)
    remove(filename)

elif task == "edit":
    filename = input("What file do you want to edit: ").lower()
    print(f"You have opted to edit the file, {filename}")
    display(filename)
    line= input("What line do you want to replace(Name: Jane or Age: 17 or Course: Math):")
    print(f"You have opted to replace {line}")
    new_line = input("What would the new line be(Name: Jane or Age: 17 or Course: Math):")

    with open(f"{filename}", "r") as file:
        content = file.read()

    content = content.replace(line, new_line)
    with open(f"{filename}", "w") as file:
        file.write(content)

else:
    print("You have entered an invalid option!")

    

    
    
    



    
