import pandas as pd

def create_plan(subjects):

    data=[]

    for subject in subjects:

        data.append({
            "Subject":subject,
            "Hours":2
        })

    return pd.DataFrame(data)