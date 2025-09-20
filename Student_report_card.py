# Student Report Card System

students = {} # dict to store student records
ids = set()  # set to keep track of unique IDs

while True:
    print("\n--- Student Report System ---")
    print("1. Add Student")
    print("2. View Student")
    print("3. Show All Students")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        sid = input("Enter Student ID: ")
        if sid in ids:
            print("ID already exists!")
            continue

        name = input("Enter name: ")
        dob = tuple(input("Enter DOB (DD MM YYYY): ").split())  # tuple
        subjects = input("Enter subjects (comma separatd): ").split(",")

        marks = []
        for sub in subjects: #loop
            m = int(input(f"Enter marks for {sub}: "))
            marks.append(m)

        students[sid] = {
            "name": name,  # Vivek Kumar
            "dob": dob,     #('02','05','2002')
            "subjects": subjects, # ['python','dsa','js']
            "marks": marks  [55,67,87]
        }
        ids.add(sid)
        print("Student added successfully!")
    
    elif choice == "2":
        sid = input("Ener Student ID!")
        if sid not in students:
            print("Student not found!")
        else:
            s = students[sid]
            print("\n--- Repost Card ---")
            print(f"Name: {s["name"]}")
            print("DOB:", "-".join(s["dob"]))
            print("Subjects & Marks:")
            total = 0
            for i, sub in enumerate(s["subjects"]):
                print(f"{sub.strip()}: {s["marks"][i]}")
                total += s["marks"][i]
            
            avg = total / len(s["marks"])
            if avg >= 90:
                grade = "A+"
            elif avg >= 75:
                grade = "A"
            elif avg >= 60:
                grade = "B"
            elif avg >= 40:
                grade = "C"
            else:
                grade = "Fail"
            print(f"Average: {avg}")
            print(f"Grade: {grade}")
    
    elif choice == "3":
        if not students:
            print("No Students yet!")
        else:
            print("\nAll Students:")
            for sid, s in students.items():
                print(f"{sid}: {s["name"]}")
    
    elif choice == "4":
        print("Exiting program .... Goodbye!")
        break
    
    else:
        print("Invalid choice, try again!")



            