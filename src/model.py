import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
from sklearn.model_selection import LeaveOneOut, cross_val_predict


def train_model(df, attendees_col, temp_col):
    X = df[[temp_col, 'rain']]
    y = df[attendees_col]

    model = LinearRegression()
    model.fit(X, y)

    # in-sample fit: how well the model describes the data it was trained on
    predictions = model.predict(X)
    fit = {
        'mse': mean_squared_error(y, predictions),
        'r2': r2_score(y, predictions),
    }

    # leave-one-out cross-validation: each session is predicted by a model
    # trained on all the others, which gives an honest estimate of how well
    # the model predicts sessions it hasn't seen (useful with only 44 rows)
    cv_predictions = cross_val_predict(LinearRegression(), X, y, cv=LeaveOneOut())
    cv = {
        'r2': r2_score(y, cv_predictions),
        'rmse': np.sqrt(mean_squared_error(y, cv_predictions)),
        'mae': mean_absolute_error(y, cv_predictions),
    }

    return model, fit, cv
