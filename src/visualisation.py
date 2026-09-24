import matplotlib.pyplot as plt

def plot_scatter(df, temp_col, attendees_col):
    plt.figure()
    plt.scatter(df[temp_col], df[attendees_col])
    plt.xlabel("Temperature")
    plt.ylabel("Attendees")
    plt.title("Attendance vs Temperature")
    plt.savefig("images/scatter.png")
    plt.close()


def plot_boxplots(df, attendees_col, temp_col):
    median_temp = df[temp_col].median()

    warm = df[df[temp_col] >= median_temp][attendees_col]
    cold = df[df[temp_col] < median_temp][attendees_col]

    plt.figure()
    plt.boxplot([cold, warm], tick_labels=["Cold", "Warm"])
    plt.title("Cold vs Warm Attendance")
    plt.savefig("images/temp_boxplot.png")
    plt.close()


def plot_rain(df, attendees_col):
    rain = df[df['rain'] == 1][attendees_col]
    no_rain = df[df['rain'] == 0][attendees_col]

    plt.figure()
    plt.boxplot([no_rain, rain], tick_labels=["No Rain", "Rain"])
    plt.title("Rain vs Attendance")
    plt.savefig("images/rain_boxplot.png")
    plt.close()