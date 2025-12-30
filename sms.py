import streamlit as st
import os
import pandas as pd
import re

FILE_NAME = "students.txt"


st.set_page_config(page_title="Student Management System", layout="wide")



#check file exist or not
def ensure_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w") as f:
            pass

def generate_student_id():
    ensure_file()
    with open(FILE_NAME, "r") as f:
        lines = f.readlines()
        if not lines:
            return 1
        last_line = lines[-1].strip().split(",")
        return int(last_line[0]) + 1

def read_students():
    ensure_file()
    students = []
    with open(FILE_NAME, "r") as f:
        for line in f:
            data = line.strip().split(",")
            if len(data) == 5:
                students.append({
                    "ID": data[0],
                    "Name": data[1],
                    "Age": data[2],
                    "Grade": data[3],
                    "Section": data[4]
                })
    return students

def write_students(students):
    with open(FILE_NAME, "w") as f:
        for s in students:
            f.write(f"{s['ID']},{s['Name']},{s['Age']},{s['Grade']},{s['Section']}\n")


def add_student():
    st.subheader("Add New Student")
    student_id = generate_student_id()
    st.write("Generate Student Id:",student_id)
    name = st.text_input("Student Name", placeholder="Enter student name")
    age = st.number_input("Age", min_value=18, max_value=100, value=18,step=1)
    grade = st.selectbox("Grade", ["A", "B", "C", "D", "E", "F"])
    section = st.radio("Section", ["A", "B", "C", "D"])

    if st.button("Save Student"):
        if not name.strip():
            st.error("Name cannot be empty!")
            return
        if not re.match("^[A-Za-z ]+$", name):
            st.error("Name can only contain letters and spaces!")
            return

        with open(FILE_NAME, "a") as f:
            f.write(f"{student_id},{name},{age},{grade},{section}\n")
        st.success("Student added successfully!")

def display_table(students):
    if students:
        df = pd.DataFrame(students)
        st.table(df)
    else:
        st.info("No students found.")


def view_students():
    st.subheader("View All Students")
    students = read_students()
    display_table(students)


def search_student():
    st.subheader("Search Student by ID")
    search_id = st.text_input("Enter Student ID", key="search_id")
    if st.button("Search"):
        if not search_id.isdigit():
            st.error("ID must be numeric!")
            return
        students = read_students()
        found = next((s for s in students if s["ID"] == search_id), None)
        if found:
            st.success("Student Found!")
            display_table([found])
        else:
            st.error("No student found with this ID.")


def update_student():
    st.subheader("Update Student Record")
    update_id = st.text_input("Enter Student ID to Update", key="upd_id")
    if st.button("Find"):
        if not update_id.isdigit():
            st.error("ID must be numeric!")
            return
        students = read_students()
        selected = next((s for s in students if s["ID"] == update_id), None)
        if not selected:
            st.error("Student not found.")
            return
        st.session_state['selected_student'] = selected

    if 'selected_student' in st.session_state:
        student = st.session_state['selected_student']
        new_name = st.text_input("Name", value=student["Name"], placeholder="Enter new name")
        new_age = st.number_input("Age", min_value=1, max_value=100, value=int(student["Age"]), step=1)
        grades = ["A","B","C","D","E","F"]
        new_grade = st.selectbox("Grade", grades, index=grades.index(student["Grade"]))

        sections = ["A","B","C","D"]
        new_section = st.radio("Section", sections, index=sections.index(student["Section"]))

        if st.button("Update Now"):
            if not new_name.strip():
                st.error("Name cannot be empty!")
                return
            if not re.match("^[A-Za-z ]+$", new_name):
                st.error("Name can only contain letters and spaces!")
                return
            students = read_students()
            for s in students:
                if s["ID"] == update_id:
                    s["Name"] = new_name
                    s["Age"] = new_age
                    s["Grade"] = new_grade
                    s["Section"] = new_section
                    break
            write_students(students)
            st.success("Record updated successfully!")
            display_table(read_students())
            del st.session_state['selected_student']


def delete_student():
    st.subheader("Delete Student Record")
    delete_id = st.text_input("Enter Student ID to Delete", key="del_id")
    if st.button("Delete"):
        if not delete_id.isdigit():
            st.error("ID must be numeric!")
            return
        students = read_students()
        new_list = [s for s in students if s["ID"] != delete_id]
        if len(new_list) == len(students):
            st.error("Student not found!")
            return
        write_students(new_list)
        st.success("Student deleted successfully!")


def main():
    st.title('Student Management System')

    menu = ["Add Student","View Students","Search Student","Update Student","Delete Student","Exit"]
    choice = st.sidebar.selectbox("Menu", menu)

    if choice=="Add Student":
        add_student()
    elif choice=="View Students":
        view_students()
    elif choice=="Search Student":
        search_student()
    elif choice=="Update Student":
        update_student()
    elif choice=="Delete Student":
        delete_student()
    elif choice=="Exit":
        st.subheader("Thank you for using the Student Management System!")
        st.stop() 


if __name__=="__main__":
    main()



