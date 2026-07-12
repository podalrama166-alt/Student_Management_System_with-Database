from database import get_connection
from student import Student

class StudentManager:

    def add_student(self, student):

        connection = get_connection()

        cursor = connection.cursor()

        query = """
        INSERT INTO students
        (name, age, gender, course, phone, email, address)
        VALUES (%s,%s,%s,%s,%s,%s,%s)
        """

        values = (
            student.name,
            student.age,
            student.gender,
            student.course,
            student.phone,
            student.email,
            student.address
        )

        cursor.execute(query, values)

        connection.commit()
        
    def display_students(self):

        connection = get_connection()

        cursor = connection.cursor()

        query = "SELECT * FROM students"

        cursor.execute(query)

        students = cursor.fetchall()

        if len(students) == 0:
            print("No students found.")
        else:
            print("\n----- Student List -----")

        for student in students:

            print(f"""
Student ID : {student[0]}
Name       : {student[1]}
Age        : {student[2]}
Gender     : {student[3]}
Course     : {student[4]}
Phone      : {student[5]}
Email      : {student[6]}
Address    : {student[7]}
-----------------------------
""")
            
    def remove_student(self, student_id):
        connection = get_connection()

        cursor = connection.cursor()
        

        query = "SELECT * FROM students WHERE student_id = %s"
        cursor.execute(query, (student_id,))
        
        q = cursor.fetchone()           # it will check whether the id is exist or not
        
        if q :
            delete_query = "DELETE FROM students WHERE student_id = %s"
            cursor.execute(delete_query, (student_id,))
        
            connection.commit()        # it will give the conformation
            print("Student Deleted Successfully")
        else :
            print("Student ID Not Found")
            
    def update_student(self, student_id):
        
        connection = get_connection()
        cursor = connection.cursor()
        
        query = "SELECT * FROM students WHERE student_id = %s"
        cursor.execute(query, (student_id,))
        
        q = cursor.fetchone()
        
        if q:
            while True :
                print("=========Update the student details=========")
                print("1. Name")
                print("2. Age")
                print("3. Gender")
                print("4. Course")
                print("5. Phone")
                print("6. Email")
                print("7. Address")
                print("8. Exit")
        
                option = int(input("Choose your option : "))
                if option == 1:
                    n_query = "UPDATE students SET name = %s WHERE student_id = %s"
                    name = input("Enter your new name     : ")
                    cursor.execute(n_query, (name, student_id))
                    connection.commit()
                    print("Name updated successfully")
                elif option == 2:
                    a_query = "UPDATE students SET age = %s WHERE student_id = %s"
                    age = input("Enter your new age       : ")
                    cursor.execute(a_query, (age, student_id))
                    connection.commit()
                    print("Age updated successfully")
                elif option == 3:
                    g_query = "UPDATE students SET gender = %s WHERE student_id = %s"
                    gender = input("Enter your gender     : ")
                    cursor.execute(g_query, (gender, student_id,))
                    connection.commit()
                    print("gender updated successfully")
                elif option == 4:
                    c_query = "UPDATE students SET course = %s WHERE student_id = %s"
                    course = input("Enter your new course : ")
                    cursor.execute(c_query, (course, student_id,))
                    connection.commit()
                    print("course updated successfully")
                elif option == 5:
                    p_query = "UPDATE students SET phone = %s WHERE student_id = %s"
                    phone = input("Enter your new phone   : ")                    
                    cursor.execute(p_query, (phone, student_id,))
                    connection.commit()
                    print("phone updated successfully")
                elif option == 6:
                    e_query = "UPDATE students SET email = %s WHERE student_id = %s"
                    email = input("Enter your new email   : ")
                    cursor.execute(e_query, (email, student_id,))
                    connection.commit()
                    print("email updated successfully")
                elif option == 7:
                    ad_query = "UPDATE students SET address = %s WHERE student_id = %s"
                    address = input("Enter your new address   : ")
                    cursor.execute(ad_query, (address, student_id,))
                    connection.commit()
                    print("address updated successfully")
                elif option == 8:
                    break
                else :
                    print("Invalid Input ! Try Again")
    def count_student(self):
        connection = get_connection()
        cursor = connection.cursor()
        
        print("1. Toal student have name")
        print("2. Course")
        
        choose = int(input("Enter your option : "))
        
        if choose == 1:
            query1 = "SELECT COUNT(name) AS total_students FROM students;"
            cursor.execute(query1)
            su = cursor.fetchone()
            print(su[0])
        elif choose == 2:
            sub = input("Enter your course : ")
            sub1 = sub.lower()
            query2 = "SELECT COUNT(*) AS total_students FROM students WHERE course = %s;"
            cursor.execute(query2, (sub1,))
            su = cursor.fetchone()
            print(su[0])
        else :
            print('Invalid Input !')
            
    def find_student(self):
        connection = get_connection()
        cursor = connection.cursor()
        print("==========Find Student Details===========")
        print("1. By using Name")
        print("2. By using ID")
        
        choose = int(input("Choose one option : "))
        if choose == 1 :
            name1 = input("Enter the name : ")
            query1 = "SELECT * FROM students WHERE name = %s"
            cursor.execute(query1, (name1, ))
            su = cursor.fetchall()
            if su:
                print("=======Students List=============")
                for student in su :
                
                    print("Student ID       :", student[0])
                    print("Student name     :", student[1])
                    print("Student age      :", student[2])
                    print("Student gender   :", student[3])
                    print("Student course   :", student[4])
                    print("Student phone    :", student[5])
                    print("Student email    :", student[6])
                    print("Student address  :", student[7])
                    print("==============================")
            else:
                print("Student Not Found !")
        elif choose == 2 :
            id = int(input("Enter the student_id : "))
            query2 = "SELECT * FROM students WHERE student_id = %s"
            cursor.execute(query2, (id, ))
            su = cursor.fetchone()
            if su:
                # student = su[0]
                
                print("Student ID       :", su[0])
                print("Student name     :", su[1])
                print("Student age      :", su[2])
                print("Student gender   :", su[3])
                print("Student course   :", su[4])
                print("Student phone    :", su[5])
                print("Student email    :", su[6])
                print("Student address  :", su[7])
            else:
                print("Student Not Found !")
        else :
            print("Invalid Input !")
      
        cursor.close()
        connection.close()