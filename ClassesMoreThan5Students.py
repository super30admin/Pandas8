import pandas as pd

def find_classes(courses: pd.DataFrame) -> pd.DataFrame:
    courses = courses.groupby('class')['student'].count()
    df = courses[courses>=5].reset_index()
    return df[['class']]