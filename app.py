students = []

def add_student(name, marks):
    students.append({
        "name": name,
        "marks": marks
    })
    print("Student added successfully!")

def view_students():
    if not students:
        return

    for student in students:
        print(f"Name: {student['name']}, Marks: {student['marks']}")

# Main program
add_student("Suman", 90)
add_student("Rahul", 85)

view_students()
#suman added this line in git main repo
#suman added this line in vs code for merging with main
#this is for the deletetion of branch suman
