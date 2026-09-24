# Attendance Insights & Weather Analysis

## Overview
This project analyses the relationship between weather conditions and attendance at cycling sessions in Kensington and Chelsea.

The purpose of this project was to determine whether weather meaningfully affects attendance.

I completed this project for Bikeworks during Winter 2025 for work experience.

## Why?

Bikeworks could use these findings to estimate the number of staff needed on a given day. For example, fewer staff may be required on a cold, rainy day compared to a warm, dry day with higher attendance.

---

## Dataset
The dataset was created by combining:
- Attendance records from Bikeworks sessions
- Weather data (temperature and precipitation)

## Preprocessing steps
- Filtered data to only include Kensington and Chelsea sessions
- Removed irrelevant columns (e.g. cycling ability)
- Matched attendance data with weather data by date
- Extracted:
  - Feels-like temperature
  - Precipitation type (rain or no rain)
- Filtered to Fridays only to reduce scheduling bias
- Removed incomplete or invalid entries

This left **44 sessions**: 26 rainy and 18 dry.

---

## Analysis & Visualisations

### 1. Attendance vs Temperature (Scatter Plot)
![Attendance vs Temperature](images/scatter.png)

This scatter plot shows the relationship between feels-like temperature and attendance.

What it shows:
- Each point represents one session
- X-axis = temperature
- Y-axis = number of attendees

Interpretation:
- There is a moderate positive correlation (r = 0.46)
- As temperature increases, attendance tends to increase
- However, the spread of points is wide, so temperature alone explains only part of the difference between sessions

---

### 2. Cold vs Warm Days (Box Plot)
![Cold vs Warm Days](images/temp_boxplot.png)

This plot compares attendance between:
- Cold days (below median temperature)
- Warm days (above median temperature)

What it shows:
- Distribution of attendance in each group
- The central line represents the median
- The box shows the spread of most values

Interpretation:
- Warm days generally have higher attendance
- However, there is significant overlap between the two groups

---

### 3. Rain vs No Rain (Box Plot)
![Rain vs No Rain](images/rain_boxplot.png)

This compares attendance on rainy and non-rainy days.

Interpretation:
- Attendance is noticeably lower on rainy days
- The difference is larger than the temperature effect

---

## Statistical Analysis

### Mean attendance
| | Rainy sessions | Dry sessions |
|---|---|---|
| Average attendance | 28.7 | 41.9 |

Rainy sessions averaged about **13 fewer attendees** than dry sessions.

### Correlation matrix
| Variable | Correlation with attendance |
|---|---|
| Temperature (feels-like) | 0.46 (moderate positive) |
| Rain | -0.52 (moderate negative) |

Rain and temperature are also related to each other (r = -0.39): rainy days in this dataset tend to be colder. This means part of the 13-attendee gap above is really a temperature effect, which is why the regression below gives a smaller figure for rain.

---

## Predictive Modelling

A linear regression model was trained using:
- Temperature
- Rain (binary variable)

### Coefficients
- **Rain:** about 10 fewer attendees, holding temperature constant
- **Temperature:** about 0.6 more attendees per 1°C, holding rain constant

### How well does it predict?
With only 44 sessions, scoring the model on the same data it was trained on would overstate its accuracy, so I also used **leave-one-out cross-validation**: each session is predicted by a model trained on the other 43.

| Metric | Training data | Leave-one-out CV |
|---|---|---|
| R² | 0.34 | 0.26 |
| Average error (MAE) | | about 8 attendees |
| RMSE | 10.2 | 10.8 |

What this means:
- Weather explains roughly a quarter of the variation in attendance on sessions the model hasn't seen
- Predictions are typically around 8 attendees off, against an average session of about 34
- Weather is a useful signal, but not enough on its own to forecast attendance accurately

---

## Key Insights

- Weather does influence attendance, but only partially
- Rain has the largest and most consistent effect, even after accounting for temperature
- Temperature has a moderate positive relationship with attendance
- Other factors (e.g. seasonality, school holidays, participant availability) likely explain much of the rest
- For staffing, the results are best used as a rough guide rather than a forecast

## Limitations
- Small dataset (44 sessions from one location), so the estimates are uncertain
- Rain is recorded as rain / no rain, with no information on how heavy it was
- The analysis shows association, not cause: other differences between rainy and dry days could contribute

---

## How to Run

```bash
pip install -r requirements.txt
python main.py
```

This prints the statistics and model results, and saves the three plots to `images/`.
