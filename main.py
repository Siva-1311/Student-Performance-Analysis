from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

PROJECT_DIR = Path(__file__).resolve().parent
DATA_FILE = PROJECT_DIR / "students.csv"
OUTPUT_DIR = PROJECT_DIR / "outputs"

REQUIRED_COLUMNS = ["student_id", "student_name", "maths", "science", "english"]


def assign_grade(average):
    if average >= 90:
        return "A+"
    if average >= 80:
        return "A"
    if average >= 70:
        return "B"
    if average >= 60:
        return "C"
    if average >= 50:
        return "D"
    if average >= 35:
        return "E"
    return "F"


def main():
    if not DATA_FILE.exists():
        print(f"Dataset not found: {DATA_FILE}")
        return

    students = pd.read_csv(DATA_FILE)

    missing = [column for column in REQUIRED_COLUMNS if column not in students.columns]
    if missing:
        print("Missing required columns:", ", ".join(missing))
        return

    subjects = ["maths", "science", "english"]

    for subject in subjects:
        students[subject] = pd.to_numeric(students[subject], errors="coerce")

    if students[subjects].isna().any().any():
        print("Some subject marks are missing or invalid. Please check students.csv.")
        return

    if ((students[subjects] < 0) | (students[subjects] > 100)).any().any():
        print("Marks must be between 0 and 100.")
        return

    students["total"] = students[subjects].sum(axis=1)
    students["average"] = students[subjects].mean(axis=1).round(2)
    students["grade"] = students["average"].apply(assign_grade)
    students["result"] = students[subjects].ge(35).all(axis=1).map(
        {True: "Pass", False: "Needs Improvement"}
    )

    OUTPUT_DIR.mkdir(exist_ok=True)

    print("\nSTUDENT PERFORMANCE ANALYSIS")
    print("=" * 35)
    print(f"Number of students : {len(students)}")
    print(f"Class average      : {students['average'].mean():.2f}")
    print(f"Highest average    : {students['average'].max():.2f}")
    print(f"Pass count         : {(students['result'] == 'Pass').sum()}")
    print(f"Needs improvement : {(students['result'] == 'Needs Improvement').sum()}")

    print("\nTOP 5 STUDENTS")
    print(students.nlargest(5, "average")[["student_name", "average", "grade"]].to_string(index=False))

    print("\nSUBJECT AVERAGES")
    subject_averages = students[subjects].mean().round(2)
    print(subject_averages.to_string())

    output_csv = OUTPUT_DIR / "student_performance_summary.csv"
    students.to_csv(output_csv, index=False)

    plt.figure(figsize=(8, 5))
    subject_averages.plot(kind="bar", title="Average Marks by Subject")
    plt.ylabel("Average marks")
    plt.xlabel("Subject")
    plt.ylim(0, 100)
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "subject_averages.png")
    plt.show()
    plt.close()

    top_students = students.nlargest(5, "average")
    plt.figure(figsize=(8, 5))
    plt.bar(top_students["student_name"], top_students["average"])
    plt.title("Top 5 Student Averages")
    plt.ylabel("Average marks")
    plt.xlabel("Student")
    plt.ylim(0, 100)
    plt.xticks(rotation=25, ha="right")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "top_5_students.png")
    plt.show()
    plt.close()

    print("\nFiles created inside the outputs folder:")
    print("- student_performance_summary.csv")
    print("- subject_averages.png")
    print("- top_5_students.png")
    print("\nAnalysis completed successfully.")


if __name__ == "__main__":
    main()
