from student import Student
from student_manager import StudentManager

manager = StudentManager()

while True:
    print("=========Choose Option========= ")
    print("1. Add Student")
    print("2. Display Student")
    print("3. Remove Student")
    print("4. Update Student Details")
    print("5. Count Student")
    print("6. Find Student Details")
    print("7. Exit")

    choice = int(input("Enter your choice : "))
    if choice == 1:
        print("=============Enter Student Details===============")
        
        name =    input("Enter your name          : ")
        age = int(input("Enter your age           : "))
        gender =  input("Enter your gender        : ")
        course =  input("Enter your course        :")
        while True :
            mob = input("Enter your mobile number : ")
            if len(mob) == 10 :
                mobile = int(mob)
                break
            else:
                print("Please Enter A Valid Mobile Nimber !")
            
        while True:
            email =input("Enter your email        : ")
            if  email.endswith("@gmail.com") == True :
                break
            else:
                print("Please Enter A Valid Email ID !")
        city =    input("Enter your city          : ")


        student = Student(name, age, gender, course, mobile, email, city)
        manager.add_student(student)
        print("============Student Addad Successfully==============")
    elif choice == 2:
        manager.display_students()
    elif choice == 3:
        student_id = int(input("Enter the ID of the Student : "))
        manager.remove_student(student_id)
    elif choice == 4 :
        student_id = int(input("Enter the ID of the Student : "))
        manager.update_student(student_id)
    elif choice == 5 :
        manager.count_student()
    elif choice == 6 :
        manager.find_student()
    elif choice == 7:
        print("You Exit from the Operations")
        print("=========Thank You ! ===========")
        break
    else:
        print("invalid Input")