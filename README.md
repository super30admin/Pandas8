# Pandas8

1 Problem 1: Find Total Time Spent By Each Employee ( https://leetcode.com/problems/find-total-time-spent-by-each-employee/ )

------------------------------------------------

rite a solution to calculate the total time in minutes spent by each employee on each day at the office. Note that within one day, an employee can enter and leave more than once. The time spent in the office for a single entry is out_time - in_time.

Return the result table in any order.

The result format is in the following example.

 

------------------------------------------------
import pandas as pd

def total_time(employees: pd.DataFrame) -> pd.DataFrame:
    result = employees.groupby('emp_id', as_index=False)['event_day', 'in_time', 'out_time'].apply(
        lambda df: pd.Series({
            'total_time': (df['out_time'] - df['in_time']).sum()
        })
    ).reset_index()
    return result[['emp_id', 'total_time']]


------------------------------------------------


2 Problem 2 : Number of Unique Subjects Taught By Each Teacher ( https://leetcode.com/problems/number-of-unique-subjects-taught-by-each-teacher/)


------------------------------------------------

Write a solution to calculate the number of unique subjects each teacher teaches in the university.

Return the result table in any order.

The result format is shown in the following example.

 

------------------------------------------------
import pandas as pd

def count_unique_subjects(teacher: pd.DataFrame) -> pd.DataFrame:
    return teacher.groupby('teacher_id')['subject_id'].nunique().reset_index(name='cnt')


------------------------------------------------


3 Problem 3 : Classes more than 5 Students ( https://leetcode.com/problems/classes-more-than-5-students/ )
 

 ------------------------------------------------
Write a solution to find all the classes that have at least five students.

Return the result table in any order.

The result format is in the following example.


------------------------------------------------
import pandas as pd

def find_classes(courses: pd.DataFrame) -> pd.DataFrame:
    return courses.groupby('class').filter(lambda x: len(x) >= 5)['class'].drop_duplicates().to_frame()

------------------------------------------------

