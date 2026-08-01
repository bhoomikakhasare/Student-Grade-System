stu_grades={ }
def add_stu(name,grade):
    stu_grades[name]=grade
    
    print(f"\n---Added {name} with a {grade}---")
    
def upd_stu(name,grade):
    if name in stu_grades:
        stu_grades[name]=grade
        print(f"\n ----{name} with marks are updated {grade}----")
    else:
        print(f"\n ----{name} is not found!!----")

def del_stu(name,grade):
    if name in stu_grades:
        del stu_grades[name]
        print(f"\n ----{name} has been successfully deleted-----")
    else:
        print(f"\n ----{name} is not found!!----")

def view_all():
    if stu_grades:
        print("\n All students:")
        for name,grade in stu_grades.items():
            print(f" \n {name} :{grade}")
    else:
        print("\n -----No students found/added-----")

def main():
    while True:
        print("\n Student Grades Management System")
        print("1. Add Student")
        print("2.Update Student")
        print("3. Delete Student")
        print("4.View Student")
        print("5.Exit")
        
        choice=int(input("Enter your choice="))
        if choice==1:
            name=input("Enter student name:")
            grade=int(input("Enter student grade:"))
            add_stu(name,grade)
        
        elif choice==2:
            name=input("Enter student name:")
            grade=int(input("Enter student grade:"))
            upd_stu(name,grade)
        
        elif choice==3:
            name=input("Enter student name:")
            del_stu(name,grade)
        
        elif choice==4:
            view_all()
        
        elif choice==5:
            print("CLOSING THE PROGRAM...")
            break
        
        else:
            print("Invalid choice")
main()         