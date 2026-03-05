# Task 1 — Process the Scores
def process_scores(students):
    avgs = {}
    for name, scores in students.items():
        avg = round(sum(scores) / len(scores), 2)
        avgs[name] = avg
    return avgs


# Task 2 — Classify the Grades
def classify_grades(avgs):
    classified = {}
    # grading thresholds (local variables)
    grade_A = 90
    grade_B = 75
    grade_C = 60
    for name, avg in avgs.items():
        if avg >= grade_A:
            grade = "A"
        elif avg >= grade_B:
            grade = "B"
        elif avg >= grade_C:
            grade = "C"
        else:
            grade = "F"
        classified[name] = (avg, grade)
    return classified


# Task 3 — Generate the Report
def generate_report(classified, passing_avg=70):
    total = 0
    passed = 0
    failed = 0
    print("===== Student Grade Report =====")
    for name, (avg, grade) in classified.items():
        total += 1
        status = "PASS" if avg >= passing_avg else "FAIL"
        if avg >= passing_avg:
            passed += 1
        else:
            failed += 1
        print(f"{name} | Average = {avg} | Grade = {grade} | Status = {status}")
    return total, passed, failed


# Main function
if __name__ == "__main__":
    students = {
        "Alice": [85, 90, 78],
        "Bob": [60, 65, 58],
        "Clara": [92, 88, 95],
    }
    avgs = process_scores(students)
    classified = classify_grades(avgs)
    total, passed, failed = generate_report(classified)
    print("================================")
    print("Total Students :", total)
    print("Passed :", passed)
    print("Failed :", failed)
