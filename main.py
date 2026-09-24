from src.load_data import load_data
from src.preprocess import preprocess_data
from src.analysis import compute_statistics
from src.model import train_model
from src.visualisation import plot_scatter, plot_boxplots, plot_rain


df = load_data("data/Kensington and Chelsea Attendees and Dates - Sheet1.csv")

df, attendees_col, temp_col = preprocess_data(df)


corr, mean_rain, mean_no_rain, rain_effect = compute_statistics(df, attendees_col, temp_col)


model, fit, cv = train_model(df, attendees_col, temp_col)

print("\nCorrelation Matrix:\n", corr)
print(f"\nSessions analysed: {len(df)} ({int(df['rain'].sum())} rainy, {int((df['rain'] == 0).sum())} dry)")
print(f"Mean attendance: rainy {mean_rain:.1f}, dry {mean_no_rain:.1f}, difference {rain_effect:.1f}")
print(f"\nRegression coefficients: temperature {model.coef_[0]:.2f} per °C, rain {model.coef_[1]:.2f}")
print(f"In-sample fit: MSE {fit['mse']:.1f}, R² {fit['r2']:.2f}")
print(f"Leave-one-out CV: R² {cv['r2']:.2f}, RMSE {cv['rmse']:.1f}, MAE {cv['mae']:.1f}")

plot_scatter(df, temp_col, attendees_col)
plot_boxplots(df, attendees_col, temp_col)
plot_rain(df, attendees_col)