# Automated Grade Classification

mark = int(input("Enter your mark: "))

if mark < 0 or mark > 100:
    print("Invalid mark")
elif mark >= 80:
    print("Grade A")
elif mark >= 70:
    print("Grade B")
elif mark >= 60:
    print("Grade C")
elif mark >= 50:
    print("Grade D")
else:
    print("Fail")
