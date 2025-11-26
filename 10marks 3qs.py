file=open("Student_details.txt","w")
name=input("Enter the name:")
age=int(input("Enter the age:"))
mobile=int(input("Enter the mobile number:"))
mail=(input("Enter the mail:"))


file.write("/n---- Student store Details----")
file.write(f"Name:{name}\n")
file.write(f"Age:{age}\n")
file.write(f"Mobile:{mobile}\n")
file.write(f"Mail:{mail}\n")
file.close()
file=open("Student_details.txt","r")
print("Reading Data file")
print(file.read())
print("filled the student details \n")
file.close()

