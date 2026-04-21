import pandas as pd

def preprocess_data(df):
    date_col = [col for col in df.columns if 'date' in col][0]
    attendees_col = [col for col in df.columns if 'attend' in col][0]
    temp_col = [col for col in df.columns if 'feel' in col][0]
    rain_col = [col for col in df.columns if 'precip' in col][0]

    df[date_col] = pd.to_datetime(df[date_col], dayfirst=True, errors='coerce')
    df = df.dropna(subset=[date_col])

    df = df[df[date_col].dt.day_name() == 'Friday']

    df['rain'] = df[rain_col].apply(lambda x: 1 if str(x).lower() == 'rain' else 0)

    df = df.dropna(subset=[attendees_col, temp_col])

    return df, attendees_col, temp_col