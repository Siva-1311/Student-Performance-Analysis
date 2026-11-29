Student Performance Analysis

A beginner-friendly Python Data Analysis project using Pandas and Matplotlib. This project analyzes student marks, calculates performance metrics, assigns grades, identifies pass status, and generates summary reports and visual charts.

Features

- Reads student marks from "students.csv"
- Calculates total and average marks
- Assigns grades based on average marks
- Checks pass status (at least 35 marks in every subject)
- Displays the top five students
- Calculates average marks for each subject
- Validates missing, invalid, and out-of-range marks
- Exports a summary CSV file
- Generates two visual charts using Matplotlib

Technologies Used

- Python
- Pandas
- Matplotlib
- CSV
- Visual Studio Code

Project Structure

student-performance-analysis/
│
├── main.py
├── students.csv
├── requirements.txt
├── README.md
├── .gitignore
│
└── outputs/
    ├── .gitkeep
    ├── student_performance_summary.csv
    ├── subject_averages.png
    └── top_5_students.png

Note: The files inside outputs/ are generated after running the program. Upload the generated files if you want them displayed in your GitHub repository.

Requirements

- Python 3.9 or newer
- pip

Installation and Execution

1. Clone or Download the Repository

Download this repository and open the project folder in Visual Studio Code.

2. Create a Virtual Environment

python -m venv .venv

3. Activate the Virtual Environment

Windows:

.venv\Scripts\activate

macOS / Linux:

source .venv/bin/activate

4. Install Required Libraries

pip install -r requirements.txt

5. Run the Project

python main.py

Output

After successful execution, the program generates the following files inside the "outputs/" folder:

- "student_performance_summary.csv" – Complete student performance report.
- "subject_averages.png" – Bar chart showing average marks by subject.
- "top_5_students.png" – Chart showing the top five students based on average marks.

Screenshots :

## Screenshots

### Subject Average Chart

![Subject Average Chart](./outputs/subject_averages.png)

### Top 5 Students

![Top 5 Students](./outputs/top_5_students.png)

Grading System

Average Marks| Grade
90–100| A+
80–89| A
70–79| B
60–69| C
50–59| D
35–49| E
Below 35| F

Pass Criteria

A student is marked as Pass only if they score at least 35 marks in every subject.

Otherwise, the result is marked as Needs Improvement.

Dataset Information

The "students.csv" file contains fictional sample student names and marks for demonstration purposes.

You can add more sample student records while maintaining the same column names:

- student_id
- student_name
- maths
- science
- english

Marks must be between 0 and 100.

Learning Outcomes

Through this project, I practiced:

- Python programming fundamentals
- Reading and processing CSV files using Pandas
- Data validation and cleaning
- Calculating totals, averages, and grades
- Sorting and identifying top-performing students
- Data visualization using Matplotlib
- Exporting analysis results into CSV files

Author

Siva
B.Tech – Computer Science and Engineering