try:
    with open("Students.txt","r")as file:
        lines = file.readlines()

        students = []
        students = {}

    for line in lines:
        line = line.strip()
        if line.startswith("Name:"):
            students["name"] = line.split(":",1)[1].strip()
        elif line.startswith("Mobile:"):
            students ["mobile"] = line.split(":", 1)[1].strip()
        elif line.startswith("Age:"):
            students ["Age"] = int(line.split(":", 1)[1].strip())
        elif line.startswith("Email:"):
            students ["email"] = line.split(":", 1)[1].strip()
        elif line == "_" *30:
            students.append(student)
            students={}
    print("----- Students with Age > 25 ------\n")
    found = Flase
    for s in students:
        if s["age"]>25:
            found = True
            print(f"Name     :{s['name']}")
            print(f"Mobile  :{s['mobile']}")
            print(f"Age     :{s['age']}")
            print(f"Email    :{s['email']}")
            print("_" *30)
    if not found:
           print("No students found with age greater than 25.")

except FileNotFoundError:
    print("Error: The file 'students.txt' doesnot exist. please strore student details first.")

     
                
