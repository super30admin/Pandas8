import pandas as pd

def find_classes(courses: pd.DataFrame) -> pd.DataFrame:
    df=courses.groupby('class')['student'].nunique().reset_index(name='count')
    df=df[df['count']>=5]
    return pd.DataFrame(df['class'])