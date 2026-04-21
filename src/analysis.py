def compute_statistics(df, attendees_col, temp_col):
    corr = df[[attendees_col, temp_col, 'rain']].corr()

    mean_rain = df[df['rain'] == 1][attendees_col].mean()
    mean_no_rain = df[df['rain'] == 0][attendees_col].mean()

    rain_effect = mean_rain - mean_no_rain

    return corr, mean_rain, mean_no_rain, rain_effect