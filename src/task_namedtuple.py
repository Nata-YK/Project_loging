from collections import namedtuple

from numpy.ma.core import around


def add_students(students_dict, name, subject, grade):
    if name in students_dict:
        students_dict[name].grades[subject] = grade
    else:
        students_dict[name] = Student(name,{subject: grade})

def add_grade(students_dict, name, subject, grade):
    if name in students_dict:
        students_dict[name].grades[subject] = grade
    else:
        print (f"Студента с именем {name} не существует")

def print_average_grades(students_dict):
    for student in students_dict.values():
        avg = around(sum(student.grades.values()) / len(student.grades.values()),2)
        print(f"Средний бал студента {student.name} равна {avg}")


if __name__ == '__main__':
    students = dict()
    Student = namedtuple('Student',['name', 'grades'] )

    add_students(students, 'Alice','математика',85)
    add_students(students, 'Alice', 'физика', 78)
    add_students(students, 'Bob', 'математика', 77)
    add_students(students, 'Bob', 'химия', 88)
    add_students(students, 'Alice', 'химия', 95)
    add_grade(students, 'Bob', 'англиский', 80)
    print_average_grades(students)
