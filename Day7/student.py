#mini project student management
def calculation_grade(marks):
    marks=int(marks)
    if marks>=90:
        return "A"
    elif marks>=75:
        return "B"
    elif marks>=50:
        return "C"
    else:
        return "Fail"
n=int(input("how many students do you want to add?"))
file=open("students.txt","a")
for i in range(n):
    print(f"\nEnter details for student{i+1}")
    name=input("enter student name:")
    marks=input("enter student marks:")
    age=input("enter the age:")
    grade=calculation_grade(marks)
    record=("Name:"+name +
            "Age:"+age +
            "Marks:"+marks+
            "Grade:"+grade +"\n")
    file.write(record)
file.close()
print("\nAll student records saved successfully!")

file=open("students.txt","r")
data=file.read()
print("\nAll student Records:")
print(data)
file.close()
          