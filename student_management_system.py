def add_student():
    id = int(input("Enter id : "))
    name = input("Enter name : ")
    rollno = int(input("Enter roll number : "))
    department = input("Enter the department : ")
    marks = int(input("Enter the marks : "))

    with open("student.txt","a") as file :

        file.write(f"{id},{name},{rollno},{department},{marks}\n")
        print("Student added successfully")
        print("==========================")

def delete_student():

    delete_id = input("Enter student ID to delete: ")

    file = open("student.txt", "r")

    students = file.readlines()

    file.close()

    file = open("student.txt", "w")

    found = False

    for student in students:

        data = student.strip().split(",")

        if data[0] == delete_id:

            found = True

        else:

            file.write(student)

    file.close()

    if found:
        print("Student deleted successfully!")
    else:
        print("Student not found!")

def search_student() :
    search_id = input("Enter id to search")

    file = open("student.txt", "r")
    
    students = file.readlines()

    file.close()

    

    found = False

    for student in students :
        data = student.strip().split(",")
        if(data[0] == search_id) :

            print("id : ",data[0])
            print("name : ",data[1])
            print("rollno : ",data[2])
            print("department : ",data[3])
            print("marks : ",data[4])

            found = True
            break

    if(found == False) :
        print("Student not found")


def display_all():
    file = open("student.txt" , "r")
    students = file.readlines()
    file.close()

    if(len(students) == 0):
        print("Students not found!")

    for student in students:
        data = student.strip().split(",")

        print("id : ",data[0])
        print("name : ",data[1])
        print("rollno : ",data[2])
        print("department : ",data[3])
        print("marks : ",data[4])
        print("\n")

def update_student():

    update_id = input("Enter student ID to update: ")

    file = open("students.txt", "r")

    students = file.readlines()

    file.close()

    file = open("students.txt", "w")

    found = False

    for student in students:

        data = student.strip().split(",")

        if data[0] == update_id:

            name = input("Enter new name: ")
            age = input("Enter new age: ")
            department = input("Enter new department: ")
            marks = input("Enter new marks: ")

            file.write(
                update_id + "," +
                name + "," +
                age + "," +
                department + "," +
                marks + "\n"
            )

            found = True

        else:

            file.write(student)

    file.close()

    if found:
        print("Student updated successfully!")
    else:
        print("Student not found!")

if __name__ == "__main__":
    while(True) :
        print("<======Student management system ======>")
        print("1.Add student ")
        print("2.Delete student ")
        print("3.Search student ")
        print("4.Display all students")
        print("5.Update student")
        print("6.Exit")
        print("========================================")

        choice = int(input("Enter your choice(1-6) :"))

        if(choice == 1) :
            add_student()

        elif(choice == 2) : 
            delete_student()

        elif(choice == 3) :
            search_student()

        elif(choice == 4):
            display_all()

        elif(choice == 5):
            update_student()

        elif(choice == 6):
            print("Exit")
            break

        else : 
            print("Please enter a valid choice")
