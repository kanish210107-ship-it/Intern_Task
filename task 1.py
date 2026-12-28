students = [    {"name": "Alice",   "scores": [85, 92, 78, 90, 88]},    {"name": "Bob",     "scores": [72, 65, 80, 68, 75]},    {"name": "Charlie", "scores": [95, 98, 92, 97, 94]},    {"name": "Diana",   "scores": [55, 60, 58, 62, 50]},    {"name": "Ethan",   "scores": [88, 84, 91, 79, 86]}, ]
def calculate_average(scores):
    total=0
    for marks in scores:
        total = total+marks
    average =total/len(scores)
    return average
def get_grade(average):
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"
def get_top_scores(scores,n):
    scores=sorted(scores,reverse=True)
    return scores[ :n]
def analyze_class(students):
    print("===== STUDENT REPORT =====")
    passed =0
    failed=0
    averages=[]
    for student in students:
        name = student["name"]
        scores = student["scores"]
        average = calculate_average(scores)
        grade = get_grade(average)
        averages.append(average)
        if(average>=60):
            status="Pass"
            passed+=1
        else:
            status = "Fail"
            failed+=1
        print(f"{name:8} | Avg:{average:.1f} | Grade:{grade} | {status}")
    total_students = len(students)
    class_average = sum(averages) / total_students

    highest = max(averages)
    lowest = min(averages)
    highest_index = averages.index(highest)
    lowest_index = averages.index(lowest)
    print("\n===== CLASS SUMMARY =====")
    print(f"Total Students : {total_students}")
    print(f"Passed         : {passed}")
    print(f"Failed         : {failed}")
    print(f"Class Average  : {class_average:.2f}")
    print(f"Highest Average: {students[highest_index]['name']} ({highest:.1f})")
    print(f"Lowest Average : {students[lowest_index]['name']} ({lowest:.1f})")
    print("\nFirst 3 students:")
    for s in students[:3]:
        print(s["name"],end=",")
    print("\nLast 2 students:")
    for s in students[-2:]:
        print(s["name"],end=",")
analyze_class(students)

