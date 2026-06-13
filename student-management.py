import mysql.connector as ms
#Database connection function
def db_connect():
    con = ms.connect(
        host = "localhost",
        user = "root",
        password = "mysql",
        database = "python"
    )
    return con

def pause():
    input("\nPress Enter to continue...")

#Add student function
def add_student():
    print("\n➕ ADD NEW STUDENT")
    id = int(input("Enter ID     : "))
    name = input("Enter Name   : ").strip()
    course = input("Enter Course : ").strip()
    age = int(input("Enter Age    : "))

    connection = db_connect()
    cursor = connection.cursor()

    cursor.execute("insert into students values(%s, %s, %s, %s)", (id, name, course, age))
    connection.commit()
    print("✅ Student added successfully!")

    cursor.close()
    connection.close()
    pause()

#View students function
def view_students():

    connection = db_connect()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()
    if not rows:
        print("⚠️ No records found")
    else:
        print("\n📋 STUDENT LIST")
        print("ID  NAME            COURSE AGE")
        print("-" * 35)
        for r in rows:
            print(f"{r[0]:<3} {r[1]:<15} {r[2]:<4} {r[3]}")

    cursor.close()
    connection.close()
    pause()

#Search student function
def search_student():
    id = int(input("\n🔍 Enter Student ID: "))
    
    connection = db_connect()
    cursor = connection.cursor()
    
    cursor.execute("select * from students where id = %s", (id,))
    result = cursor.fetchone()
    if result:
        print("\n🎯 STUDENT FOUND")
        print(f"ID     : {result[0]}")
        print(f"Name   : {result[1]}")
        print(f"Course : {result[2]}")
        print(f"Age    : {result[3]}")
    else:
        print("❌ Student not found")
    
    cursor.close()
    connection.close()
    pause()
#Update student function
def update_student():
    
    id = int(input("\n✏️ Enter Student ID to update: "))

    connection = db_connect()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM students WHERE id = %s", (id,))
    row = cursor.fetchone()

    if not row:
        print("❌ Student not found")
        cursor.close()
        connection.close()
        pause()
        return
    
    print("\nLeave blank to keep old value")
    name = input(f"Name [{row[1]}]: ") or row[1]
    course = input(f"Course [{row[2]}]: ") or row[2]
    age_input = input(f"Age [{row[3]}]: ")
    age = int(age_input) if age_input else row[3]
    
    confirm = input("Confirm update? (y/n): ").lower()
    if confirm == 'y':
        cursor.execute("UPDATE students SET name=%s, course=%s, age=%s WHERE id=%s", (name, course, age, id))
        connection.commit()
        print("✅ Student updated!")
    else:
        print("❎ Update cancelled")
    
    cursor.close()
    connection.close()
    pause()
#Delete student function
def delete_student():
    
    id = int(input("\n🗑️ Enter Student ID to delete: "))

    connection = db_connect()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM students WHERE id = %s", (id,))
    row = cursor.fetchone()

    if not row:
        print("❌ Student not found")
        cursor.close()
        connection.close()
        pause()
        return

    print(f"\n⚠️ Delete student: {row[1]} ({row[2]})")
    confirm = input("Are you sure? (y/n): ").lower()

    if confirm == 'y':
        cursor.execute("DELETE FROM students WHERE id = %s", (id,))
        connection.commit()
        print("✅ Student deleted!")
    else:
        print("❎ Deletion cancelled")

    cursor.close()
    connection.close()
    pause()

#User menu function
def user_menu():
    while True:
        print("\n" + "=" * 40)
        print("🎓 STUDENT MANAGEMENT SYSTEM")
        print("=" * 40)
        print("1️⃣  Add Student")
        print("2️⃣  View All Students")
        print("3️⃣  Search Student")
        print("4️⃣  Update Student")
        print("5️⃣  Delete Student")
        print("0️⃣  Exit")

        choice = input("\nChoose an option: ")

        try:
            if choice == "1":
                add_student()
            elif choice == "2":
                view_students()
            elif choice == "3":
                search_student()
            elif choice == "4":
                update_student()
            elif choice == "5":
                delete_student()
            elif choice == "0":
                print("\n👋 Thank you for using the system!")
                break
            else:
                print("⚠️ Invalid choice")

        except ValueError:
            print("⚠️ Please enter valid input")
        except ms.Error as e:
            print("❌ Database Error:", e)

#Starting project
user_menu()