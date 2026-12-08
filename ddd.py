import csv

# ข้อมูลตัวอย่าง
data = [
    ["Name", "Role", "Salary"],
    ["Somchai", "Developer", 45000],
    ["Somsri", "Designer", 40000]
]

# บันทึกเป็นไฟล์ CSV
with open("employees.csv", "w", newline="", encoding="utf-8-sig") as file:
    writer = csv.writer(file)
    writer.writerows(data)

print("บันทึกไฟล์ employees.csv สำเร็จ! เปิดใน Excelได้เลย")
 def  calculate_grade(score):
    if score >= 80:
        return "A"
    elif score >= 70:
        return "B"
    elif score >= 60:
        return "C"
    elif score >= 50:
        return "D"
    else:
        return "F"

# ทดสอบใช้งาน
student_score = 75
print(f"คะแนน {student_score} ได้เกรด: {calculate_grade(student_score)}")






