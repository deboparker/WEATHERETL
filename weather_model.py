# PART 2
# -1 creating the brand new script called  weather model
#first need to install libraries because I am creating a new py file
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import StandardScaler
import matplotlib.pyplot as plt

#2loading data
# This opens your CSV and tells pandas the datetime column contains dates, not plain text.

#2 loading data
df = pd.read_csv("weather_data.csv")
df["datetime"] = pd.to_datetime(df["datetime"])
df["temperature_2m"] = (df["temperature_2m"] * 9/5) + 32  # ← right here ← add this line
#SAVING ANOTHER FILE 
df.to_csv("weather_data_fahrenheit.csv", index=False)

# 3feature engineering/ converting dates into numbers for scklearn to understand
df["day_of_year"] = df ["datetime"].dt.dayofyear
df ["year"] = df ["datetime"].dt.year
df ["month"] = df ["datetime"].dt.month

# 4 Daily averages calculated by making hourly into one daily row 
daily = df.groupby("date").agg({
    "temperature_2m" : "mean" ,
    "precipitation" : "sum",
    "windspeed_10m" : "mean",
    "day_of_year" : "first", 
    "year" : "first",
    "month" : "first",
}).reset_index()
daily["date"] = pd.to_datetime(daily["date"])
#Checking the format of the datetime, but this was only showing me a series?
type (df["datetime"])
#so I ran this instead
df["datetime"].dtype

#5 building the predictive model for temperature only?
X = daily[["day_of_year", "year", "month"]]
y = daily["temperature_2m"]
model = LinearRegression()
model.fit(X, y)

# 6detecting the anomally by setin the  threshold for the residuals
daily["predicted_temp"] = model.predict(X)
daily["residual"] = daily["temperature_2m"] - daily["predicted_temp"]
threshold = 3 * daily["residual"].std()
daily["anomaly"] = daily["residual"].abs() > threshold
print("\n🚨 Anomaly Dates Detected:")
print(daily[daily["anomaly"]][["date", "temperature_2m", "predicted_temp", "residual"]].to_string(index=False))

# 7 -march 2027 prediction
future = pd.DataFrame({
    "day_of_year": [77],   # March 18
    "year": [2027],
    "month": [3]
})
prediction = model.predict(future)
print(f"Predicted temperature for March 18, 2027: {prediction[0]:.1f}°F")


#8 creating the visual for march 2027 prediction

#added three lines 
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
plt.figure(figsize=(14, 6))
plt.plot(daily["date"], daily["temperature_2m"], label="Actual", alpha=0.5)
plt.plot(daily["date"], daily["predicted_temp"], label="Predicted", linewidth=2)
plt.scatter(daily[daily["anomaly"]]["date"],
            daily[daily["anomaly"]]["temperature_2m"],
            color="red", label="Anomaly", zorder=5)
plt.title("Austin TX — 10 Year Temperature Trend (°F)")
plt.xlabel("Date")
plt.ylabel("Temperature (°F)")
plt.legend()
plt.gca().xaxis.set_major_locator(mdates.YearLocator(2))      # ← changed
plt.gca().xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
plt.gcf().autofmt_xdate()
plt.tight_layout()
plt.show()

# print of anomalies
plt.tight_layout()
plt.show()

# 8 added for the anomaly
for _, row in daily[daily["anomaly"]].iterrows():
    plt.annotate(
        row["date"].strftime("%b %Y"),
        xy=(row["date"], row["temperature_2m"]),
        xytext=(10, -15),
        textcoords="offset points",
        fontsize=8,
        color="red"
    )


# what the weather will be the same time next year, and also confirm if right now is an anomaly 
# 8 added for the anomlly
for _, row in daily[daily["anomaly"]].iterrows():
    plt.annotate(
        row["date"].strftime("%b %Y"),
        xy=(row["date"], row["temperature_2m"]),
        xytext=(10, -15),
        textcoords="offset points",
        fontsize=8,
        color="red"
    )
# 9 now looking at march since 16' ( only showing all march as one color)
march_data = daily[daily["month"] == 3]

plt.figure(figsize=(14, 6))
plt.plot(march_data["date"], march_data["temperature_2m"], 
         label="Actual March Temps", alpha=0.7, color="steelblue")
plt.plot(march_data["date"], march_data["predicted_temp"], 
         label="Predicted", linewidth=2, color="orange")
plt.scatter(march_data[march_data["anomaly"]]["date"],
            march_data[march_data["anomaly"]]["temperature_2m"],
            color="red", label="Anomaly", zorder=5, s=100)
plt.title("Austin TX — March Temperature Trend 2016-2026 (°F)")
plt.xlabel("Year")
plt.ylabel("Temperature (°F)")
plt.gca().xaxis.set_major_locator(mdates.YearLocator(2))
plt.gca().xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
plt.gcf().autofmt_xdate()
plt.legend()
plt.tight_layout()
plt.show()

# 10 now conducting a season trend analysis of march for each year
# CHART 2 — March temperatures by year with color gradient
import matplotlib.cm as cm
import numpy as np

# Filter to March only
march = daily[daily["month"] == 3].copy()

# Get list of unique years
years = sorted(march["year"].unique())

# Create color gradient — light to dark blue across years
colors = cm.Blues(np.linspace(0.3, 1.0, len(years)))

plt.figure(figsize=(14, 6))

# Plot one line per year
for i, year in enumerate(years):
    year_data = march[march["year"] == year]
    plt.plot(
        year_data["day_of_year"],
        year_data["temperature_2m"],
        color=colors[i],
        label=str(year),
        linewidth=1.5
    )

# # Highlight anomalies in March
import matplotlib.cm as cm
import numpy as np
z = np.polyfit(march["day_of_year"], march["temperature_2m"], 1)
p = np.poly1d(z)
plt.plot(
    sorted(march["day_of_year"].unique()),
    p(sorted(march["day_of_year"].unique())),
    color="red",
    linewidth=2,
    linestyle="--",
    label="Overall March Trend"
)
march_anomalies = march[march["anomaly"] == True]
plt.scatter(
    march_anomalies["day_of_year"],
    march_anomalies["temperature_2m"],
    color="red", zorder=5, s=100, label="Anomaly"
)

plt.title("Austin TX — March Temperature by Year 2016-2026 (°F)")
plt.xlabel("Day of Year (March = days 60-90)")
plt.ylabel("Temperature (°F)")
plt.legend(loc="upper right", fontsize=7, ncol=2)
plt.tight_layout()
plt.show()

#anomally dates




# looking at march each year indivisually has its own line

# Now am adding 
# installing libraries for prediction model IN THE TERMINAL
# pip install scikit-learn matplotlib
# look for the two outputs
