from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

def train_model(df, attendees_col, temp_col):
    X = df[[temp_col, 'rain']]
    y = df[attendees_col]

    model = LinearRegression()
    model.fit(X, y)

    predictions = model.predict(X)

    mse = mean_squared_error(y, predictions)
    r2 = r2_score(y, predictions)

    return model, mse, r2