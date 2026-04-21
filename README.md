# Attendance Insights & Weather Analysis

# Overview
This project analyses the relationship between weather conditions and attendance at cycling sessions in Kensington and Chelsea.

The purpose of this project was to determine whether weather meaningfully affects attendance.

I completed this project for Bikeworks during Winter 2025 for work experience.
# Why?

Bikeworks could use these findings to estimate the number of staff needed on a given day. For example, fewer staff may be required on a cold, rainy day compared to a warm, dry day with higher atttendance.

---

# Dataset
The dataset was created by combining:
- Attendance records from Bikeworks sessions
- Weather data (temperature and precipitation)

# Preprocessing steps:
- Filtered data to only include Kensington and Chelsea sessions
- Removed irrelevant columns (e.g. cycling ability)
- Matched attendance data with weather data by date
- Extracted:
-Feelslike temperature
- Preciptype (rain or no rain)
- Filtered to Fridays only to reduce scheduling bias
- Removed incomplete or invalid entries



# Analysis & Visualisations

# 1. Attendance vs Temperature (Scatter Plot)
![Attendance vs Temperature](images/scatter.png)

This scatter plot shows the relationship between feels-like temperature and attendance.

What it shows:
- Each point represents one session
- X-axis = temperature
- Y-axis = number of attendes

Interpretation:
- There is a weak positive correlation
- As temperature increases, attendance tends to increase slightly
- However, the spread of points is wide so the relationship is not strong

This suggests temperature has some influence, but is not a major factor on its own.

---

# 2. Cold vs Warm Days (Box Plot)
![Cold vs Warm Days](images/temp_boxplot.png)

This plot compares attendance between:
- Cold days (below median temperature)
- Warm days (above median temperature)

What it shows:
- Distribution of attendance in each group
- The central line represents  the median
- The box shows the spread of most values

Interpretation:
- Warm days generally have higher average attendance
- However, there is significant overlap between the two groups

This suggests that temperature has a small but inconsistant effect.

---

# 3. Rain vs No Rain (Box Plot)
![Rain vs No Rain](images/rain_boxplot.png)

This compares attendance on:
- Rainy days
- Non-rainy days

What it shows:
- Clear separation between the two distributions

Interpretation:
- Attendance is consistently lower on rainy days
- The difference is larger than the temperature effect
- Rain appears to have a stronger and more reliable impact than temperature

---

# Statistical Analysis

# Mean Effects
- Rain decreases attendance by approximately 8–9 people
- Each 1°C increase in temperature increases attendance by roughly 0.4 people

This shows rain has a significantly larger effect than temperature.

---

# Correlation Matrix

| Variable    | Relationship with Attendance |
|------------|-----------------------------|
| Temperature | Weak positive correlation   |
| Rain        | Moderate negative correlation |

Interpretation:
- Temperature slightly increases attendance
- Rain reduces attendance more noticeably

---

# Predictive Modelling

A linear regression model was trained using:
- Temperature
- Rain (binary variable)

# Results:
- Mean Squared Error (MSE): ~130  
- R² Score: Negative  

What this means:
- Predictions are, on average, ~11 attendees off
- The model performs worse than simply predicting the mean

This shows weather alone is not sufficient to predict attendance accurately.

---

# Key Insights

- Weather does influence attendance, but only partially
- Rain has a larger and more consistent impact than temperature
- Temperature shows only a weak positive relationship
- Other factors (e.g. scheduling, seasonality, participant availability) likely play a larger role

---

# How to Run

```bash
pip install -r requirements.txt
python main.py