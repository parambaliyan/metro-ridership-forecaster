# Metro Ridership Forecaster
Forecasting New York subway ridership using MTA daily data.

Author: Param Baliyan
Organisation: Nexora Technologie
Status: Setup and data inspection


# Metro Ridership Forecaster
Forecasts daily New York subway ridership using MTA data (from 2022).

## Results
| Model | MAE | RMSE |
|---|---|---|
| Linear regression | 140,907 | 184,456 |
| Same day last week | 180,181 | 323,491 |
| Random Forest | 198,521 | 259,987 |
| 7-day moving average | 669,414 | 761,995 |

## How can you run this 
    pip install -r requirements.txt
    python -m streamlit run app/app.py

## Dataset
https://catalog.data.gov/dataset/mta-daily-ridership-and-traffic-beginning-2020

## Author
Param Baliyan, Nexora Technologie