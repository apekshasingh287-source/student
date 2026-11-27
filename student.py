def student_details(name, usn, college, city, email):

    student = {
        "name": name,
        "usn": usn,
        "college": college,
        "city": city,
        "email": email
    }
    return student

student = student_details(
    "Apeksha",
    "01FE25ICA029",
    "KLE Tech",
    "Hubli",
    "apeksha@gmail.com"
)
print("===== STUDENT DETAILS =====")
print("Student Name:", student["name"])
print("USN:", student["usn"])
print("College Name:", student["college"])
print("City:", student["city"])
print("Email ID:", student["email"])
