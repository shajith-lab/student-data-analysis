# Student Data Analysis Tool

A Python project that uses **Pandas** to clean and analyze student performance data, uncovering key patterns and trends to support better academic decision-making.

## Features

- Loads raw student data from CSV
- Handles missing values using median imputation
- Applies grouping and filtering to generate summaries:
  - Average exam score by subject
  - Average exam score by grade
  - Impact of attendance on performance
  - Study hours vs. exam score correlation
  - Performance breakdown by gender
- Exports cleaned data and summary reports as CSV files

## Project Structure

```
student-data-analysis/
├── analysis.py              # Main analysis script
├── student_data.csv          # Raw sample dataset
├── requirements.txt          # Python dependencies
├── outputs/                  # Generated after running the script
│   ├── cleaned_student_data.csv
│   ├── avg_score_by_subject.csv
│   ├── avg_score_by_grade.csv
│   └── avg_score_by_gender.csv
└── README.md
```

## Setup

1. Clone the repository
   ```bash
   git clone https://github.com/<your-username>/student-data-analysis.git
   cd student-data-analysis
   ```

2. Install dependencies
   ```bash
   pip install -r requirements.txt
   ```

3. Run the analysis
   ```bash
   python analysis.py
   ```

## Sample Output

```
Average exam score by subject:
History             71.1
Math                70.9
Computer Science    70.1
English             68.6
Science             67.1

Students with attendance below 75%: 30 (avg score: 66.7)
High performers (score > 85): 32 students, averaging 4.8 study hours/week
```

## Key Insight

Improved data accessibility by cleaning and restructuring raw student records, cutting manual review effort and enabling faster, data-driven insights for academic teams.

## Tech Stack

- Python 3
- Pandas

## Author

Shaji — BCA Student, Rathinam College of Arts and Science (TIPS Global)
