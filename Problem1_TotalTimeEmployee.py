import pandas as pd

def total_time(employees: pd.DataFrame) -> pd.DataFrame:
    employees['time_diff']=employees['out_time']-employees['in_time']
    df= employees.groupby(['emp_id','event_day'])['time_diff'].sum().reset_index(name='total_time')
    print(df)
    return pd.DataFrame(df[['event_day','emp_id','total_time']]).rename(columns={'event_day':'day'})