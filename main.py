from src.load_data import load_data
from src.preprocess import preprocess_data
from src.analysis import compute_statistics
from src.model import train_model
from src.visualisation import plot_scatter, plot_boxplots, plot_rain


df = load_data("data/Kensington and Chelsea Attendees and Dates - Sheet1.csv")

df, attendees_col, temp_col = preprocess_data(df)


corr, mean_rain, mean_no_rain, rain_effect = compute_statistics(df, attendees_col, temp_col)


model, mse, r2 = train_model(df, attendees_col, temp_col)

print("\nCorrelation Matrix:\n", corr)
print(f"\nRain effect: {rain_effect:.2f}")
print(f"MSE: {mse:.2f}, R²: {r2:.2f}")

plot_scatter(df, temp_col, attendees_col)
plot_boxplots(df, attendees_col, temp_col)
plot_rain(df, attendees_col)