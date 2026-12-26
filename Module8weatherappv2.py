"""
weatherapp v2 - NYC Weather Analysis
"""

import requests
import pandas as pd
import matplotlib.pyplot as plt

def main():
    # Dataset retrieval from open-meteo API
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": 40.7128,
        "longitude": -74.0060,
        "hourly": "temperature_2m,precipitation,relative_humidity_2m,wind_speed_10m",
        "temperature_unit": "fahrenheit",
        "wind_speed_unit": "mph",
        "precipitation_unit": "inch",
        "timezone": "America/New_York",
        "forecast_days": 7
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        hourly = data["hourly"]

        # Load into pandas DataFrame
        df = pd.DataFrame(hourly)
        print(f"Loaded {len(df)} hourly rows from Open-Meteo")

    except requests.exceptions.RequestException as e:
        print(f"API Error: {e}")
        print("Check your internet connection and try again.")
        return

    # Cleaning procedure
    # Rename columns for readability
    df = df.rename(columns={
        "time": "datetime",
        "temperature_2m": "temp_f",
        "precipitation": "precip_in",
        "relative_humidity_2m": "humidity",
        "wind_speed_10m": "wind_mph"
    })

    # Correct data type: string -> datetime
    df["datetime"] = pd.to_datetime(df["datetime"])

    # Handle missing values: forward-fill, then fill any remaining with 0
    df = df.ffill().fillna(0)

    # Duplicate removal
    df = df.drop_duplicates(subset=["datetime"])

    # Columns (Grouping data)
    df["date"] = df["datetime"].dt.date
    df["hour"] = df["datetime"].dt.hour

    # Filtering and grouping
    # Filter: only daytime hours (7am - 7pm)
    daytime = df[(df["hour"] >= 7) & (df["hour"] <= 19)]

    # Group by date to get daily summary
    daily = df.groupby("date").agg(
        avg_temp=("temp_f", "mean"),
        max_temp=("temp_f", "max"),
        min_temp=("temp_f", "min"),
        total_precip=("precip_in", "sum"),
        avg_humidity=("humidity", "mean")
    ).reset_index()

    # Stats summary
    # Analysis question: "What was NYC weather like this week?"
    avg_temp_all = df["temp_f"].mean()
    total_precip_all = df["precip_in"].sum()
    hottest_row = daily.loc[daily["max_temp"].idxmax()]
    rainy_days = (daily["total_precip"] > 0).sum()

    print("\n=== SUMMARY STATISTICS ===")
    print(f"1. Average Temp (7 days): {avg_temp_all:.1f}°F")
    print(f"2. Total Precipitation (7 days): {total_precip_all:.2f} inches")
    print(f"3. Hottest Day: {hottest_row['date']} at {hottest_row['max_temp']:.1f}°F")
    print(f"4. Days with Rain: {rainy_days} out of {len(daily)} days")
    print(f"5. Daytime Avg Temp: {daytime['temp_f'].mean():.1f}°F")
    print("\nDaily Summary:")
    print(daily.to_string(index=False))

    # Visualization
    # Chart 1: Line Graph - Temperature over time
    plt.figure(figsize=(10, 4))
    plt.plot(df["datetime"], df["temp_f"], color="#E67E22")
    plt.title("NYC Hourly Temperature - Next 7 Days")
    plt.xlabel("Date / Time")
    plt.ylabel("Temperature (°F)")
    plt.xticks(rotation=30)
    plt.tight_layout()
    plt.show()

    # Chart 2: Bar Chart - Average Temp by Day
    plt.figure(figsize=(8, 4))
    plt.bar(daily["date"].astype(str), daily["avg_temp"], color="#4A90D9")
    plt.title("NYC Average Temperature by Day")
    plt.xlabel("Date")
    plt.ylabel("Avg Temp (°F)")
    plt.xticks(rotation=30)
    plt.tight_layout()
    plt.show()

    # Chart 3: Histogram - Distribution of Temperatures
    plt.figure(figsize=(8, 4))
    plt.hist(df["temp_f"], bins=15, color="#2ECC71", edgecolor="white")
    plt.title("Distribution of Hourly Temperatures in NYC")
    plt.xlabel("Temperature (°F)")
    plt.ylabel("Number of Hours")
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    main()