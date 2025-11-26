try:
    with open("students.txt","r")as file:
        content=file.readlines()
        count=0
        for line in content:
            if line.strip() == "_" * 30:
                count += 1
                print("Total number of syudents stored in life:",count)
except FileNotFoundError:
    print("Error: The file 'student.txt' does not exist.please stroe student details first.")
                

