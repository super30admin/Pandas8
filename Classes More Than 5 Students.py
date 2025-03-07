import pandas as pd

def find_classes(courses: pd.DataFrame) -> pd.DataFrame:
    courses=courses.groupby(['class'])['student'].count().reset_index()
    df=courses[courses['student']>=5]
    return df[['class']]
    