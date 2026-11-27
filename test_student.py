from student import student_details

def test_student_name():
    result = student_details("Apeksha", "01FE25ICA029", "KLE Tech", "Hubli")
    assert result["name"] == "Apeksha"

def test_student_usn():
    result = student_details("Apeksha", "01FE25ICA029", "KLE Tech", "Hubli")
    assert result["usn"] == "01FE25ICA029"

def test_college_name():
    result = student_details("Apeksha", "01FE25ICA029", "KLE Tech", "Hubli")
    assert result["college"] == "KLE Tech"

def test_student_city():
    result = student_details("Apeksha", "01FE25ICA029", "KLE Tech", "Hubli")
    assert result["city"] == "Hubli"
