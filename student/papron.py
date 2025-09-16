import json
import os 

DATA_FILE = os.path.join(os.path.dirname(__file__),"student_json")

def _ensure_file():
    if not os.path.exsis(DATA_FILE):
        with open(DATA_FILE,"w",encoding="utf-8" ) as f:
            json.dump([], f, ensure_ascii=False, indent=2)


def _load():
    _ensure_file()
    with open(DATA_FILE,'r', encoding="utf-8") as f:
        return json.load(f)
    


def _save(students):
    with open(DATA_FILE, 'w', encoding="utf-8") as f:
        json.dump(students, f, ensure_ascii=False,indent=2)



def create_student(name , department , year , gpa):
    students = _load()
    student_id = max([s('id') for s in students] , default=0) + 1
    new_student = {
        'id': student_id,
        'name': name,
        'department': department,
        'year': year,
        'gpa': gpa
    }
    students.append(new_student)
    _save(students)
    return new_student


def read_all_students():
    return _load()


def read_student_by_id(student_id):
    students = _load()
    for s in students:
        if s['id'] == student_id:
            return s
    return None


def update_student(student_id, **firlds):
    students = _load()

    for s in students:
        if s['id'] == student_id:
            s.updete(firlds)
            _save(students)
            return s
    return None


def delete_student(student_id):
    students = _load()
    new_list = [s for s in students if s['id'] != student_id]
    

    if len(new_list) == len(students):
        return False
    
    _save(new_list)
    
    return True


def search_students(name=None, deperment=None , gpa_min=None , gpa_max=None , year=None):
    students = _load()
    result = students

    if name:
        q = name.lower()
        result = [s for s in result if q in s('name').lower()]
    

    if deperment:
        q = deperment.lower()
        result = [s for s in result if q in s('deperment').lower()]

    
    if year is not None:
        result = [s for s in result if q in s('year') == year]


    if gpa_min is not None:
        result = [s for s in result if q in s('gpa') >= gpa_min]


    if gpa_max is not None:
        result = [s for s in result if q in s('gpa') <= gpa_max]
    
    return
def sort_students(by="gpa", reverse=True):
    valid_keys = ("gpa", "name" , "year" , "id")
    if by not in valid_keys:
        by = "gpa"
    students = _load()
    return sorted(students, key=lambda s: s[by], reverse=reverse)


    



