from pathlib import Path
import pandas as pd
import streamlit as st
from pandas.tseries.holiday import USFederalHolidayCalendar
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, root_mean_squared_error

ROOT = Path(__file__).resolve().parents[1]
data = pd.read_csv(ROOT / "data/processed/subway_daily.csv", parse_dates=["date"])

def features(df):
    d = df.copy()
    d["r"] = d["ridership"] / 1e6
    d["lag_1"] = d["r"].shift(1)
    d["lag_7"] = d["r"].shift(7)
    d["avg_7"] = d["r"].shift(1).rolling(7).mean()
    hol = USFederalHolidayCalendar().holidays("2021-12-01", "2030-12-31")
    d["holiday"] = d["date"].isin(hol).astype(int)
    d["holiday_last_week"] = (d["date"] - pd.Timedelta(days=7)).isin(hol).astype(int)
    for i in range(7):
        d[f"day_{i}"] = (d["date"].dt.dayofweek == i).astype(int)
    return d

d = features(data).dropna()
cols = [c for c in d.columns if c not in ["date", "ridership", "r"]]

# Test on the last 90 days
train, test = d.iloc[:-90], d.iloc[-90:]
pred = LinearRegression().fit(train[cols], train["r"]).predict(test[cols]) * 1e6

# Forecast the day after the data ends
next_date = data["date"].max() + pd.Timedelta(days=1)
future = pd.concat([data, pd.DataFrame({"date": [next_date]})], ignore_index=True)
model = LinearRegression().fit(d[cols], d["r"])
next_value = model.predict(features(future)[cols].tail(1))[0] * 1e6

st.title("Metro Ridership Forecaster")
st.caption("New York subway, MTA daily data")

a, b, c = st.columns(3)
a.metric(f"Forecast {next_date:%d %b %Y}", f"{next_value / 1e6:.2f} M")
b.metric("Test MAE", f"{mean_absolute_error(test['ridership'], pred):,.0f}")
c.metric("Test RMSE", f"{root_mean_squared_error(test['ridership'], pred):,.0f}")

st.subheader("Historical ridership")
start, end = st.slider("Date range",
    min_value=data["date"].min().date(), max_value=data["date"].max().date(),
    value=(data["date"].min().date(), data["date"].max().date()))
view = data[data["date"].dt.date.between(start, end)]
st.line_chart(view.set_index("date")["ridership"])

st.subheader("Actual vs predicted (last 90 days)")
st.line_chart(pd.DataFrame(
    {"Actual": test["ridership"].values, "Predicted": pred}, index=test["date"]))