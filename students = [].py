students = []

while True:

    print("\n1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":

        name = input("Enter Name: ")
        age = input("Enter Age: ")

        student = {
            "name": name,
            "age": age
        }

        students.append(student)

        print("Student Added!")

    elif choice == "2":

        for s in students:
            print(s)

    elif choice == "3":

        name = input("Enter Name: ")

        found = False

        for s in students:
            if s["name"] == name:
                print(s)
                found = True

        if not found:
            print("Not Found")

    elif choice == "4":

        name = input("Enter Name: ")

        for s in students:
            if s["name"] == name:
                students.remove(s)
                print("Deleted")
                break

    elif choice == "5":
        break

    else:
        print("Invalid Choice")