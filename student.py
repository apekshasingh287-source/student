def student_details(name, usn, college, city):

    student = {
        "name": name,
        "usn": usn,
        "college": college,
        "city": city
    }

    return student


student = student_details(
    "Apeksha",
    "01FE25ICA029",
    "KLE Tech",
    "Hubli"
)

print("===== STUDENT DETAILS =====")
print("Student Name:", student["name"])
print("USN:", student["usn"])
print("College Name:", student["college"])
print("City:", student["city"])
