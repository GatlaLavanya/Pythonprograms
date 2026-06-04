def get_grade(marks):
    if marks>=90:
     return "A"
    elif marks>=80:
     return "B"
    elif marks>=60:
      return "C"
    elif marks>=40:
      return "D"
    else:
      return "F"
marks=float(input("enter marks:"))
grade=get_grade(marks) 
print("Grade:",grade)   