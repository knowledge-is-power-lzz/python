students = []

for i in range(3):
    print(f"\n--- 输入第 {i+1} 个学生 ---")
    name = input("姓名: ")
    age = input("年龄: ")
    score = input("成绩: ")
    students.append((name, age, score))

print("\n姓名\t年龄\t成绩")
for name, age, score in students:
    print(f"{name}\t{age}\t{score}")