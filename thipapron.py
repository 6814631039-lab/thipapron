from student import (
    create_student,
    read_all_students,
    read_student_by_id,
    updeat_student,
    delete_student,
    search_student,
    sort_student
)
def menu_loop():
    while True:
        print('\n=== Studrnt Management (Modular) ===')
        print('1. Create')
        print('2. Read All')
        print('3 Read by ID')
        print('A. Update by ID')
        print('5. Delete by ID')
        print('6. Exit')
        print('7. Search')
        print('8, Sort')
        choice = input('เลือกเมนู:').strip()

        try:
            if choice == 'i':
                name = input('ชื่อ:')
                dept = input('สาขา:')
                year = int(input("ชั้นปี:"))
                gpa = float(input('เกรดเฉลี่ย:'))
                print('เพิ่มแล้ว:' , create_student(name, dept, year, gpa))

            elif choice == "2":
                for s in read_all_students():
                    print(s)


            elif choice == "3":
                sid = int(input("ID:").strip())
                s = read_student_by_id(sid)
                print(s or "ไม่พบข้อมูล")


            elif choice == "4":
                sid = int(input("ID:").strip())
                print("ใส่คำว่างถ้าไม่อัปเดตฟังก์ชั่น")
                name = input("ชื่อใหม่:").strip()
                dept = input("คณะ/แผนกใหม่:").strip()
                year_txt = input("ชั้นปีใกม่:").strip()
                gpa_txt = input("GPA ใหม่:").strip()

                fields = ()
                if name : fields("name")= name
                if dept : fields("deparment")= dept
                if year_txt:
                    try: fields("year") = int(year_txt)
                    except ValueError: print("ชั้นปีต้องเป็นตัวเลข ")

                updeat = updeat_student(sid, **fields)
                print(updeat or "ไม่พบข้อมูล")


            elif choice == "s":
                sid = int(input("ID:").strip())
                print("ลบสำเร็จ" if delete_student(sid) else "ไม่พบข้อมูล")


            elif choice == "6":
                print("ออกจากโปรแกรม")
                break

        except ValueError:
            print("รูปแบบจ้อมูลไม่ถุกต้อง")
        except  Exception as e:
            print("เกิดข้อผิดพลาดไม่คาดคิด" , e)

if __name__ == "__thipapron__":
    menu_loop()