# **Topic 47: Forecasting, Predictive Analytics and Anomaly Detection**

So far, we have learned how to analyze historical business data, build dashboards, generate automated reports, implement conversational BI and develop AI-powered business insights.

Now we will learn how to predict future business performance and automatically detect unusual behavior.

Imagine management asks:

- What will our revenue be over the next three months?
- How many documents can we expect to process next week?
- When will our organization's LLM token quota be exhausted?
- Is today's inference expenditure unusually high?
- Which customers are likely to discontinue their subscriptions?
- Will our existing infrastructure handle next month's workload?

These questions require **predictive analytics, time-series forecasting and anomaly detection**.

This topic combines traditional machine learning, statistical modeling, deep learning, Python, AI agents and business intelligence.

# **Part A: Predictive Analytics Fundamentals**

## **47.1 What is predictive analytics?**

Predictive analytics uses historical data, statistical techniques and machine learning models to estimate future outcomes.

| Business problem          | Prediction                        |
| ------------------------- | --------------------------------- |
| Sales management          | Next month's revenue              |
| Customer management       | Probability of customer churn     |
| Inventory management      | Future product demand             |
| Financial management      | Expected expenditure              |
| Infrastructure management | Future CPU and memory utilization |
| AI application management | Future token consumption          |
| Judicial data processing  | Expected document completion date |
| Contract management       | Probability of renewal            |
| Operations management     | Expected processing backlog       |

## **47.2 Forecasting vs prediction vs anomaly detection**

| Forecasting                            | Prediction                                 | Anomaly detection                      |
| -------------------------------------- | ------------------------------------------ | -------------------------------------- |
| Estimates future time-dependent values | Estimates an unknown outcome               | Identifies unusual observations        |
| Usually involves historical sequences  | Can use time-dependent or independent data | Can operate on historical or live data |
| Revenue next month                     | Customer churn probability                 | Unusual revenue decline                |
| Future token usage                     | Probability of extraction failure          | Unexpected token consumption           |
| Future server load                     | Document classification                    | Abnormal server utilization            |

Forecasting is a specific type of prediction where time plays an important role.

## **47.3 Predictive analytics vs Generative AI**

| Predictive AI                           | Generative AI                                      |
| --------------------------------------- | -------------------------------------------------- |
| Predicts numerical values or categories | Generates content                                  |
| Regression, XGBoost, ARIMA              | Claude, GPT and other LLMs                         |
| Evaluated using statistical metrics     | Evaluated using task-specific and language metrics |
| Predict next month's revenue            | Explain the revenue forecast                       |
| Detect unusual transactions             | Summarize the detected anomalies                   |

A production AI Business Analyst should combine both.

**Historical business data**

Revenue, expenses, orders, usage and operational metrics

**Forecasting models**Predict future values

**Anomaly detection**Identify unusual behavior

**LLM analytical agent**

Interpret predictions, investigate findings and explain uncertainty

**Dashboard, alerts and decision support**

The forecasting model produces the numerical prediction. The LLM helps management understand that prediction.

# **Part B: Time-Series Analysis**

## **47.4 What is a time series?**

A time series is a sequence of observations indexed by time.

Consider this monthly revenue dataset.

| Month     | Revenue |
| --------- | ------- |
| January   | ₹30L    |
| February  | ₹32L    |
| March     | ₹35L    |
| April     | ₹34L    |
| May       | ₹38L    |
| June      | ₹40L    |
| July      | ₹42L    |
| August    | ₹40L    |
| September | ₹45L    |
| October   | ₹50L    |
| November  | ₹35L    |

₹30L₹35L₹40L₹45L₹50LJanFebMarAprMayJunJulAugSepOctNov

The order of observations matters because previous values may influence future values.

## **47.5 Time-series terminology**

| Term                | Meaning                                                 |
| ------------------- | ------------------------------------------------------- |
| Timestamp           | Time associated with an observation                     |
| Frequency           | Hourly, daily, weekly or monthly                        |
| Forecast horizon    | Number of future periods to predict                     |
| Lookback window     | Historical observations used for prediction             |
| Lag                 | Observation from an earlier period                      |
| Trend               | Long-term movement                                      |
| Seasonality         | Repeating pattern at a known frequency                  |
| Cyclicity           | Longer fluctuations without a fixed period              |
| Noise               | Random or unexplained variation                         |
| Residual            | Difference between actual and fitted or predicted value |
| Exogenous variable  | External explanatory variable                           |
| Prediction interval | Estimated range for a future observation                |

## **47.6 Components of a time series**

A time series can contain trend, seasonality and residual variation.

An additive representation is:

\\[ Y_t=T_t+S_t+R_t \\]

A multiplicative representation is:

\\[ Y_t=T_t\times S_t\times R_t \\]

**Trend**

Long-term upward or downward movement

**Seasonality**

A pattern repeating at a predictable interval

**Residual variation**

Unexplained fluctuations remaining after modeling

**Observed time series**

Combined trend, seasonal behavior and variation

Examples of seasonality include increased retail demand during festivals, lower office software usage on weekends and increased enterprise reporting activity at month-end.

## **47.7 Additive vs multiplicative seasonality**

| Additive                                       | Multiplicative                                        |
| ---------------------------------------------- | ----------------------------------------------------- |
| Seasonal effect remains approximately constant | Seasonal effect changes with the series level         |
| Revenue increases by ₹5L every December        | Revenue increases by approximately 20% every December |
| Suitable for constant-amplitude fluctuations   | Suitable for proportional fluctuations                |

Multiplicative models typically require positive observations.

# **Part C: Stationarity and Autocorrelation**

## **47.8 What is stationarity?**

A weakly stationary time series has statistical properties that remain stable over time, including its mean, variance and autocovariance at a given lag.

**Stationary time series**

Fluctuations around a relatively stable mean.

**Non-stationary time series**

The mean changes over time because of an upward trend.

Many traditional time-series models require stationary behavior after appropriate transformations.

## **47.9 Why is stationarity important?**

Suppose monthly token consumption is continuously increasing as more customers join your application.

The average usage from two years ago may no longer represent current usage.

If a statistical model assumes a stable historical mean, it may generate misleading predictions.

Techniques used to address non-stationarity include differencing, logarithmic transformations, detrending and seasonal differencing.

## **47.10 What is differencing?**

Differencing calculates the change between consecutive observations.

\\[ Y'\_t=Y_t-Y\_{t-1} \\]

Example:

| Month    | Revenue | First difference |
| -------- | ------- | ---------------- |
| January  | 30      | N/A              |
| February | 32      | 2                |
| March    | 35      | 3                |
| April    | 34      | -1               |
| May      | 38      | 4                |

Python:

```
df["revenue_diff"] = (    df["revenue"].diff())
```

Seasonal differencing for monthly data:

```
df["seasonal_diff"] = (    df["revenue"].diff(12))
```

Differencing can help remove trends and seasonal patterns, although it does not guarantee stationarity.

## **47.11 Augmented Dickey-Fuller test**

The Augmented Dickey-Fuller test, or ADF test, is a statistical test for a unit root.

```
from statsmodels.tsa.stattools import adfullerresult = adfuller(    df["revenue"].dropna())print("ADF statistic:", result[0])print("P-value:", result[1])
```

| Hypothesis             | Meaning                                                                |
| ---------------------- | ---------------------------------------------------------------------- |
| Null hypothesis        | The series has a unit root                                             |
| Alternative hypothesis | The series is stationary around the specified deterministic components |

A p-value below 0.05 is commonly interpreted as evidence against the null hypothesis.

However, the test has limitations, especially with small datasets, structural breaks and inappropriate model specifications.

## **47.12 ADF vs KPSS**

| ADF                                | KPSS                                           |
| ---------------------------------- | ---------------------------------------------- |
| Null hypothesis is a unit root     | Null hypothesis is level or trend stationarity |
| Tests evidence against a unit root | Tests evidence against stationarity            |
| Useful for differencing decisions  | Useful as a complementary test                 |

Using both tests along with visualization and domain knowledge can provide a more informative assessment.

## **47.13 What is autocorrelation?**

Autocorrelation measures the relationship between a time series and its own previous values.

For example, today's LLM token consumption might be related to yesterday's consumption.

```
df["revenue"].autocorr(lag=1)
```

Autocorrelation at lag seven can help identify weekly relationships in daily data.

## **47.14 ACF vs PACF**

| ACF                                        | PACF                                                               |
| ------------------------------------------ | ------------------------------------------------------------------ |
| Autocorrelation Function                   | Partial Autocorrelation Function                                   |
| Measures correlation across different lags | Measures lag relationships after controlling for intermediate lags |
| Helps identify seasonal patterns           | Helps investigate direct autoregressive relationships              |
| Useful in selecting MA components          | Useful in selecting AR components                                  |

```
from statsmodels.graphics.tsaplots import (    plot_acf,    plot_pacf)import matplotlib.pyplot as pltplot_acf(series, lags=12)plot_pacf(series, lags=12)plt.show()
```

The available number of observations must be sufficient for the selected lag count.

# **Part D: Preparing Time-Series Data**

## **47.15 Create a time-series DataFrame**

```
import pandas as pddf = pd.DataFrame({    "month": pd.date_range(        start="2026-01-01",        periods=11,        freq="MS"    ),    "revenue": [        30, 32, 35, 34, 38, 40,        42, 40, 45, 50, 35    ]})df = (    df.set_index("month")    .sort_index())series = df["revenue"]
```

Here, `MS` represents month-start frequency.

## **47.16 Time-series resampling**

Suppose your database contains individual LLM requests.

You want to forecast daily token consumption rather than individual requests.

```
usage["created_at"] = pd.to_datetime(    usage["created_at"],    utc=True)usage = usage.set_index("created_at")usage = usage.tz_convert(    "Asia/Kolkata")daily_usage = (    usage["total_tokens"]    .resample("D")    .sum(min_count=1))
```

The resampling operation converts irregular request-level records into daily analytical observations.

## **47.17 Missing timestamps**

Suppose the following daily information is available:

| Date       | Revenue |
| ---------- | ------- |
| December 1 | ₹2L     |
| December 2 | ₹3L     |
| December 4 | ₹4L     |

December 3 is missing.

```
daily = daily.asfreq("D")
```

The missing date can now appear as a missing value.

Possible treatments:

| Technique              | Suitable situation                                  |
| ---------------------- | --------------------------------------------------- |
| Fill with zero         | Verified complete data with no activity             |
| Forward fill           | Measurements representing persistent states         |
| Interpolation          | Estimating suitable missing continuous observations |
| Model-based imputation | More complex missing-data patterns                  |
| Leave missing          | Model supports missing values                       |
| Exclude or quarantine  | Data-quality issue prevents reliable analysis       |

Never automatically assume missing revenue or missing token usage is zero.

## **47.18 Outlier treatment before forecasting**

Not every unusual observation should be removed.

For example, a festival sale may produce genuinely high revenue, while a duplicated transaction may produce incorrect revenue.

The former is a legitimate business event. The latter is a data-quality problem.

Distinguish measurement errors, recurring events, one-time business events and structural changes before transforming the dataset.

# **Part E: Baseline Forecasting Models**

## **47.19 Why establish a baseline?**

Before implementing ARIMA, XGBoost, LSTM or transformer-based forecasting, establish a simple baseline.

If a complex model cannot outperform a simple historical forecast on unseen data, the additional complexity may not be justified.

## **47.20 Naive forecasting**

The naive method assumes that the next observation will equal the latest observation.

\\[ \hat{Y}\_{t+1}=Y_t \\]

If November revenue is ₹35 lakh, the naive December forecast is ₹35 lakh.

```
forecast = series.iloc[-1]
```

## **47.21 Seasonal naive forecasting**

The seasonal naive method predicts using the corresponding value from the previous seasonal cycle.

For example, December revenue is predicted using the previous December's revenue.

For daily business usage with weekly seasonality:

```
forecast = daily_usage.iloc[-7]
```

This can be a strong baseline for recurring business patterns.

## **47.22 Mean forecasting**

The historical mean is used as the forecast.

```
forecast = series.mean()
```

This is most appropriate when the series fluctuates around a relatively stable level without significant trend or seasonality.

## **47.23 Moving-average forecasting**

A moving average calculates the average of a specified number of recent observations.

\\[ MA_t=\frac{Y_t+Y\_{t-1}+\cdots+Y\_{t-n+1}}{n} \\]

For September, October and November:

\\[ Forecast=\frac{45+50+35}{3} \\]

\\[ Forecast=43.33\text{ lakh} \\]

Python:

```
moving_average = (    series.rolling(window=3).mean())next_month = moving_average.iloc[-1]
```

## **47.24 Interactive moving-average forecasting**

### **Moving-average forecasting simulator**

Historical window

**3 months**

December forecast

# **₹43.33L**

Latest actual revenue

# **₹35L**

Actual revenue

Moving average

Forecast = average of the latest 3 observations. A larger window generally produces smoother but slower-reacting forecasts.

## **47.25 Limitations of moving averages**

Moving averages may lag behind genuine trends, fail to capture seasonality and react slowly to sudden structural changes.

They also assign equal importance to every observation inside the selected window.

Exponential smoothing addresses the last limitation by assigning greater weight to recent observations.

# **Part F: Exponential Smoothing**

## **47.26 Simple Exponential Smoothing (SES)**

Simple Exponential Smoothing assigns exponentially decreasing weights to older observations.

\\[ S_t=\alpha Y_t+(1-\alpha)S\_{t-1} \\]

Where \\(\alpha\\) is the smoothing parameter between zero and one.

| Alpha       | Behavior                                |
| ----------- | --------------------------------------- |
| Near zero   | Smooth forecast, slower reaction        |
| Near one    | Greater emphasis on recent observations |
| Exactly one | Equivalent to the latest-value forecast |

## **47.27 Interactive exponential smoothing**

### **Exponential smoothing simulator**

Smoothing parameter (alpha)

**0.30**

Next-period forecast

# **₹40.79 lakh**

Actual

Smoothed

Educational implementation initialized with the first observation. Change alpha to see how quickly the model responds to November's revenue decline.

## **47.28 Implement exponential smoothing**

```
pip install statsmodels
```

```
from statsmodels.tsa.holtwinters import (    SimpleExpSmoothing)model = SimpleExpSmoothing(    series,    initialization_method="estimated")fitted = model.fit(    optimized=True)forecast = fitted.forecast(3)print(forecast)
```

The model can estimate smoothing parameters from historical data.

## **47.29 Holt's linear trend method**

Simple Exponential Smoothing models the series level but does not explicitly model a changing trend.

Holt's method models both level and trend.

```
from statsmodels.tsa.holtwinters import Holtmodel = Holt(    series,    damped_trend=True,    initialization_method="estimated")fitted = model.fit()forecast = fitted.forecast(3)
```

A damped trend reduces indefinite linear extrapolation of the historical trend.

## **47.30 Holt-Winters method**

Holt-Winters incorporates three components:

| Component   | Parameter |
| ----------- | --------- |
| Level       | Alpha     |
| Trend       | Beta      |
| Seasonality | Gamma     |

```
from statsmodels.tsa.holtwinters import (    ExponentialSmoothing)model = ExponentialSmoothing(    monthly_history,    trend="add",    seasonal="add",    seasonal_periods=12,    initialization_method="estimated")fitted = model.fit()forecast = fitted.forecast(6)
```

Here, `monthly_history` should contain enough complete historical seasonal cycles. Our eleven-month example is insufficient for reliable annual seasonal modeling.

Statsmodels provides Simple Exponential Smoothing, Holt and Holt-Winters implementations.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://www.statsmodels.org\&sz=32)

statsmodels 0.15.0



## **47.31 Comparison of smoothing models**

| Model                        | Level | Trend | Seasonality |
| ---------------------------- | ----- | ----- | ----------- |
| Simple Exponential Smoothing | Yes   | No    | No          |
| Holt                         | Yes   | Yes   | No          |
| Holt-Winters                 | Yes   | Yes   | Yes         |

# **Part G: ARIMA and SARIMA**

## **47.32 What is ARIMA?**

ARIMA stands for **AutoRegressive Integrated Moving Average**.

It combines three components:

| Component      | Parameter | Meaning                         |
| -------------- | --------- | ------------------------------- |
| Autoregressive | p         | Uses previous observations      |
| Integrated     | d         | Applies differencing            |
| Moving Average | q         | Uses previous prediction errors |

An ARIMA model is represented as:

\\[ ARIMA(p,d,q) \\]

For example:

```
ARIMA(2,1,1)

p = 2 autoregressive lags
d = 1 order of differencing
q = 1 moving-average error lag
```

## **47.33 Autoregressive model — AR**

An autoregressive model predicts a value using previous observations.

\\[ Y_t=c+\phi_1Y\_{t-1}+\phi_2Y\_{t-2}+\epsilon_t \\]

For example, daily request volume might depend on the previous two days' request volumes.

## **47.34 Moving Average model — MA**

The MA component models relationships with previous error terms.

\\[ Y_t=\mu+\epsilon_t+\theta_1\epsilon\_{t-1} \\]

**Important interview distinction:** The MA component of ARIMA is not the same as calculating a rolling average of historical observations.

## **47.35 Integrated component — I**

The integrated component applies differencing to help address non-stationarity.

| Value of d | Meaning                   |
| ---------- | ------------------------- |
| 0          | No differencing           |
| 1          | First-order differencing  |
| 2          | Second-order differencing |

Excessive differencing may introduce unnecessary noise and degrade forecasting performance.

## **47.36 Implement ARIMA using Python**

```
from statsmodels.tsa.arima.model import ARIMAmodel = ARIMA(    series,    order=(1, 1, 1))fitted = model.fit()forecast = fitted.forecast(    steps=3)print(forecast)
```

The order is illustrative. Actual order selection should be based on model diagnostics and out-of-sample evaluation.

Eleven observations are enough to demonstrate the API but too few to establish reliable production forecasting accuracy.

## **47.37 Model selection using AIC and BIC**

AIC stands for Akaike Information Criterion.

\\[ AIC=2k-2\ln(L) \\]

BIC stands for Bayesian Information Criterion.

\\[ BIC=k\ln(n)-2\ln(L) \\]

Where \\(k\\) is the number of estimated parameters, \\(n\\) is the number of observations and \\(L\\) is the maximized likelihood.

Both criteria balance model fit and complexity. Lower values are generally preferred among appropriately comparable models.

They should not replace realistic forecast backtesting.

## **47.38 Residual diagnostics**

A good forecasting model should ideally leave little predictable structure in its residuals.

Common diagnostic checks include residual plots, residual autocorrelation, Ljung-Box tests, bias and changes in residual variance.

```
from statsmodels.stats.diagnostic import (    acorr_ljungbox)diagnostics = acorr_ljungbox(    fitted.resid.dropna(),    lags=[5],    return_df=True)
```

Use lag counts and model-degree adjustments appropriate to the fitted model and available history.

## **47.39 What is SARIMA?**

SARIMA extends ARIMA by adding seasonal components.

\\[ SARIMA(p,d,q)(P,D,Q)\_s \\]

| Parameter | Meaning                 |
| --------- | ----------------------- |
| p, d, q   | Non-seasonal components |
| P, D, Q   | Seasonal components     |
| s         | Seasonal period         |

Examples:

| Dataset                                | Possible seasonal period |
| -------------------------------------- | ------------------------ |
| Daily data with weekly seasonality     | 7                        |
| Hourly data with daily seasonality     | 24                       |
| Monthly data with annual seasonality   | 12                       |
| Quarterly data with annual seasonality | 4                        |

## **47.40 Implement SARIMA**

```
from statsmodels.tsa.statespace.sarimax import (    SARIMAX)model = SARIMAX(    monthly_history,    order=(1, 1, 1),    seasonal_order=(1, 1, 1, 12))fitted = model.fit(    disp=False)forecast = fitted.forecast(    steps=6)
```

The same model family supports external explanatory variables through the `exog` parameter.

## **47.41 ARIMA vs SARIMA vs SARIMAX**

| Model   | Trend/differencing | Seasonal terms                 | External variables        |
| ------- | ------------------ | ------------------------------ | ------------------------- |
| ARIMA   | Yes                | Not in the basic specification | Possible ARIMAX extension |
| SARIMA  | Yes                | Yes                            | No                        |
| SARIMAX | Yes                | Yes                            | Supported                 |

Statsmodels provides implementations for these model families and associated forecasting and diagnostic functionality.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://www.statsmodels.org\&sz=32)

statsmodels 0.15.0



# **Part H: Prophet Forecasting**

## **47.42 What is Prophet?**

Prophet is a forecasting framework designed for time-series data with trend, seasonality and calendar effects.

A simplified representation is:

\\[ Y(t)=g(t)+s(t)+h(t)+\epsilon_t \\]

Where \\(g(t)\\) is trend, \\(s(t)\\) is seasonality and \\(h(t)\\) represents holiday or event effects.

Prophet is useful when business users want to account for holidays, promotional campaigns and changes in historical growth.

## **47.43 Implement Prophet**

```
pip install prophet
```

```
from prophet import Prophetprophet_data = (    series.reset_index()    .rename(columns={        "month": "ds",        "revenue": "y"    }))model = Prophet(    yearly_seasonality=False,    weekly_seasonality=False,    daily_seasonality=False)model.fit(prophet_data)future = model.make_future_dataframe(    periods=3,    freq="MS")forecast = model.predict(future)print(    forecast[        ["ds", "yhat", "yhat_lower", "yhat_upper"]    ].tail(3))
```

Here, annual seasonality is deliberately disabled because our sample contains less than one year of monthly data.

## **47.44 Changepoints in Prophet**

A changepoint represents a time at which the underlying trend may change.

Examples include:

| Event                     | Potential effect                 |
| ------------------------- | -------------------------------- |
| New subscription plan     | Changes recurring revenue growth |
| New AI feature launch     | Changes token usage              |
| Pricing revision          | Changes demand                   |
| Infrastructure migration  | Changes operating costs          |
| Major customer onboarding | Changes request volume           |

Changepoints can help a forecasting model adapt to historical trend changes, but they cannot independently predict unknown future disruptions.

# **Part I: Machine Learning-Based Forecasting**

## **47.45 How is ML forecasting different?**

Traditional statistical forecasting models usually explicitly model temporal structure.

Machine learning forecasting often transforms historical observations into supervised learning features.

Suppose we want to forecast tomorrow's request volume.

| Feature                    | Example                   |
| -------------------------- | ------------------------- |
| Yesterday's requests       | 10,000                    |
| Requests two days ago      | 9,800                     |
| Previous week's requests   | 8,500                     |
| Previous seven-day average | 9,200                     |
| Day of week                | Monday                    |
| Active users               | 1,200                     |
| Holiday indicator          | False                     |
| Target                     | Tomorrow's request volume |

A regression model learns relationships between these features and the target.

## **47.46 Lag features**

```
df["lag_1"] = (    df["revenue"].shift(1))df["lag_2"] = (    df["revenue"].shift(2))df["lag_3"] = (    df["revenue"].shift(3))
```

Example:

| Month    | Revenue | Lag 1 | Lag 2 |
| -------- | ------- | ----- | ----- |
| January  | 30      | N/A   | N/A   |
| February | 32      | 30    | N/A   |
| March    | 35      | 32    | 30    |
| April    | 34      | 35    | 32    |

Lag features allow ordinary regression models to incorporate historical observations.

## **47.47 Rolling features**

```
df["rolling_mean_3"] = (    df["revenue"]    .shift(1)    .rolling(3)    .mean())df["rolling_std_3"] = (    df["revenue"]    .shift(1)    .rolling(3)    .std())
```

The `shift(1)` prevents the target observation from being included in its own historical features.

This is extremely important for avoiding data leakage.

## **47.48 Calendar features**

```
df["year"] = df.index.yeardf["month_number"] = df.index.monthdf["quarter"] = df.index.quarterdf["day_of_week"] = df.index.dayofweek
```

For daily data, useful calendar features include weekdays, weekends, month-end, public holidays and billing-cycle dates.

For monthly forecasting, month and quarter are generally more meaningful than the weekday of the month-start timestamp.

## **47.49 Cyclical feature encoding**

December and January are adjacent in a yearly cycle, even though their numerical month values are 12 and 1.

Sine and cosine encoding can represent this relationship.

```
import numpy as npdf["month_sin"] = np.sin(    2 * np.pi * df.index.month / 12)df["month_cos"] = np.cos(    2 * np.pi * df.index.month / 12)
```

Cyclical encoding preserves the proximity of December and January.

## **47.50 Regression models used for forecasting**

| Model                     | Strength                                   |
| ------------------------- | ------------------------------------------ |
| Linear Regression         | Simple and interpretable relationships     |
| Ridge Regression          | Regularized linear forecasting             |
| Random Forest             | Nonlinear relationships                    |
| XGBoost                   | Gradient-boosted decision trees            |
| LightGBM                  | Efficient gradient boosting                |
| CatBoost                  | Useful categorical-feature support         |
| Support Vector Regression | Nonlinear regression for suitable datasets |

Tree-based models can model nonlinear relationships and interactions, but they may struggle to extrapolate trends beyond the patterns observed during training.

## **47.51 XGBoost forecasting example**

```
pip install xgboost scikit-learn
```

```
from xgboost import XGBRegressorfrom sklearn.metrics import mean_absolute_error# Assume daily_df contains sufficient historical# daily observations indexed by date.data = daily_df.copy()data["lag_1"] = data["requests"].shift(1)data["lag_7"] = data["requests"].shift(7)data["rolling_mean_7"] = (    data["requests"]    .shift(1)    .rolling(7)    .mean())data["day_of_week"] = data.index.dayofweekdata = data.dropna()features = [    "lag_1",    "lag_7",    "rolling_mean_7",    "day_of_week"]split = int(len(data) * 0.8)train = data.iloc[:split]test = data.iloc[split:]model = XGBRegressor(
```

This example evaluates sequential one-step forecasts using historical observations available before each prediction.

It does not represent a fixed-origin multi-day forecast where future actual observations remain unavailable.

# **Part J: Multi-Step Forecasting Strategies**

## **47.52 Recursive forecasting**

A recursive model predicts one future observation and then uses its own prediction to forecast the next observation.

**Historical values**

Actual observations through November

**December prediction**

Model predicts ₹40L

**January prediction**

December's predicted value becomes an input

**February prediction**

Previous predictions become inputs

The main disadvantage is error accumulation. Incorrect earlier predictions can influence subsequent predictions.

## **47.53 Direct forecasting**

Train separate models for different forecast horizons.

```
Model 1 → Tomorrow
Model 2 → Two days from now
Model 3 → Three days from now
```

Direct forecasting avoids feeding previous predictions back into subsequent models but may require more training and maintenance.

## **47.54 Multi-output forecasting**

A single model predicts multiple future observations simultaneously.

```
Historical sequence
        ↓
Forecasting model
        ↓
[Day 1, Day 2, Day 3, ..., Day 30]
```

## **47.55 Comparison**

| Strategy     | Advantage                        | Limitation            |
| ------------ | -------------------------------- | --------------------- |
| Recursive    | One reusable model               | Error accumulation    |
| Direct       | Horizon-specific optimization    | Multiple models       |
| Multi-output | Predicts entire horizon together | More complex training |

Select the strategy according to business requirements, available data and observed forecasting accuracy.

# **Part K: Deep Learning for Time-Series Forecasting**

## **47.56 Why use deep learning?**

Deep learning models can learn complex nonlinear temporal patterns across long sequences and multiple related time series.

They can be useful when sufficient historical data is available and simpler approaches have measurable limitations.

## **47.57 RNN — Recurrent Neural Network**

An RNN processes sequential information while maintaining a hidden state.

\\[ h_t=f(W_xx_t+W_hh\_{t-1}+b) \\]

The hidden state carries information between sequential observations.

Ordinary RNNs can struggle with learning long-term dependencies because of vanishing and exploding gradients.

## **47.58 LSTM — Long Short-Term Memory**

LSTM is a recurrent neural network architecture designed to improve learning across longer sequences.

It uses a cell state and gates.

| Gate        | Responsibility                             |
| ----------- | ------------------------------------------ |
| Forget gate | Controls retained previous information     |
| Input gate  | Controls new information written to memory |
| Output gate | Controls exposed hidden-state information  |

An LSTM forecasting model may use the previous 30 days of request volume to predict the next day.

Input shape:

```
(batch_size, sequence_length, features)

Example:
(32, 30, 5)
```

This represents 32 training samples, each containing 30 historical time steps and five features.

## **47.59 Create sliding-window training sequences**

```
import numpy as npdef create_sequences(values, lookback):    X = []    y = []    for i in range(lookback, len(values)):        X.append(            values[i - lookback:i]        )        y.append(values[i])    return np.array(X), np.array(y)
```

Example:

```
values = np.array([    10, 12, 14, 16, 18, 20])X, y = create_sequences(    values,    lookback=3)
```

Expected result:

```
X:
[[10, 12, 14],
 [12, 14, 16],
 [14, 16, 18]]

y:
[16, 18, 20]
```

## **47.60 Build an LSTM forecasting model**

```
from tensorflow.keras.models import Sequentialfrom tensorflow.keras.layers import (    Input,    LSTM,    Dense)model = Sequential([    Input(shape=(30, 1)),    LSTM(64),    Dense(32, activation="relu"),    Dense(1)])model.compile(    optimizer="adam",    loss="mse",    metrics=["mae"])
```

Training:

```
model.fit(    X_train,    y_train,    validation_data=(        X_validation,        y_validation    ),    epochs=50,    batch_size=32,    shuffle=False)
```

The dataset must be split chronologically, and scaling parameters must be fitted using training data only.

A deep learning model is not justified for our eleven-month illustrative dataset.

## **47.61 GRU vs LSTM**

| GRU                        | LSTM                            |
| -------------------------- | ------------------------------- |
| Gated Recurrent Unit       | Long Short-Term Memory          |
| Update and reset gates     | Input, forget and output gates  |
| Generally fewer parameters | Separate cell and hidden states |
| Often simpler to train     | Flexible memory control         |

Neither model is universally superior. Compare their actual performance.

## **47.62 Transformer-based forecasting**

Transformers use attention mechanisms to learn relationships across different time steps.

This connects directly to the transformer architecture and attention concepts we covered in the GenAI phase.

Forecasting architectures include:

| Architecture                | General approach                                  |
| --------------------------- | ------------------------------------------------- |
| Temporal Fusion Transformer | Multi-horizon forecasting with variable selection |
| PatchTST                    | Processes patches of time-series observations     |
| Informer                    | Efficient attention for long sequences            |
| iTransformer                | Attention across variables                        |
| N-BEATS                     | Deep forecasting using residual blocks            |
| N-HiTS                      | Hierarchical interpolation for forecasting        |

N-BEATS and N-HiTS are neural forecasting architectures rather than transformer architectures.

# **Part L: Time-Series Foundation Models**

## **47.63 What is a time-series foundation model?**

A time-series foundation model is pretrained on large collections of time-series datasets and can be applied to new forecasting problems, often without training a separate model from scratch.

This is conceptually similar to pretrained language models.

| Language foundation model          | Time-series foundation model                     |
| ---------------------------------- | ------------------------------------------------ |
| Learns patterns from text          | Learns patterns from numerical sequences         |
| Predicts text tokens               | Predicts future time-series observations         |
| Can answer unseen questions        | Can forecast unseen time series                  |
| Supports prompting and fine-tuning | May support zero-shot forecasting and adaptation |

## **47.64 Examples of foundation forecasting models**

| Model family | Developer       |
| ------------ | --------------- |
| Chronos      | Amazon          |
| TimesFM      | Google Research |
| Moirai       | Salesforce      |
| TimeGPT      | Nixtla          |

Google's TimesFM is a pretrained foundation model specifically designed for time-series forecasting.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://github.com\&sz=32)

GitHub

&#x20;Other model families include Chronos and Moirai, with varying architectures, licenses and forecasting capabilities.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://tsfm.ai\&sz=32)

Time Series Foundation Models



## **47.65 What is zero-shot forecasting?**

Zero-shot forecasting means applying a pretrained forecasting model to a new time series without fitting a new model specifically on that series.

```
Historical business data
          ↓
Pretrained forecasting model
          ↓
Future predictions
```

For your AI Business Analyst project, this could reduce the need to train an individual forecasting model for every newly uploaded business dataset.

However, zero-shot performance must still be evaluated against appropriate baselines.

## **47.66 Point forecasts vs probabilistic forecasts**

A point forecast produces one expected or central value.

```
December revenue: ₹42 lakh
```

A probabilistic forecast describes uncertainty about future values.

```
P10 forecast: ₹32 lakh
P50 forecast: ₹42 lakh
P90 forecast: ₹52 lakh
```

This means the model estimates a distribution of potential future outcomes rather than a single exact value.

Probabilistic forecasting is particularly useful for infrastructure capacity planning, inventory management and business risk analysis.

# **Part M: Data Leakage and Time-Series Validation**

## **47.67 What is data leakage?**

Data leakage occurs when information that would not be available at prediction time is used to train or evaluate a model.

It can make a forecasting model appear highly accurate during testing but perform poorly in production.

Incorrect implementation:

```
df["rolling_mean"] = (    df["revenue"].rolling(3).mean())
```

If the model predicts the current row's revenue, this feature includes the target value.

Correct implementation:

```
df["rolling_mean"] = (    df["revenue"]    .shift(1)    .rolling(3)    .mean())
```

## **47.68 Why random train-test splitting is problematic**

A random split can place future observations in the training dataset while evaluating earlier observations.

**Incorrect: random split**

The model may learn from future observations.

**Correct: chronological split**

Earlier observationsLater observations

Training

Testing

Time-series validation should preserve the chronological order of information.

## **47.69 Walk-forward validation**

Walk-forward validation repeatedly trains on historical observations and evaluates predictions on subsequent observations.

Fold 1

Fold 2

Fold 3

Training

Validation

Future

This more closely simulates actual forecasting behavior.

## **47.70 TimeSeriesSplit in scikit-learn**

```
from sklearn.model_selection import (    TimeSeriesSplit)tscv = TimeSeriesSplit(    n_splits=5,    test_size=7)for train_idx, test_idx in tscv.split(X):    X_train = X.iloc[train_idx]    X_test = X.iloc[test_idx]    y_train = y.iloc[train_idx]    y_test = y.iloc[test_idx]    model.fit(        X_train,        y_train    )    predictions = model.predict(        X_test    )
```

`TimeSeriesSplit` is specifically designed to preserve temporal ordering in cross-validation.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://scikit-learn.org\&sz=32)

scikit-learn 1.9.1 documentation



Depending on the forecast horizon and feature construction, you may also need an appropriate gap between training and validation observations.

## **47.71 Common sources of forecasting leakage**

| Leakage source                                       | Prevention                                                  |
| ---------------------------------------------------- | ----------------------------------------------------------- |
| Random temporal split                                | Chronological validation                                    |
| Current target included in rolling features          | Shift historical features                                   |
| Scaling entire dataset before splitting              | Fit scaler on training data                                 |
| Future actual marketing expenditure                  | Use known future plans or separate forecasts                |
| Future customer activity                             | Restrict features to information available at forecast time |
| Interpolation using future values                    | Use forecast-time-compatible imputation                     |
| Hyperparameter tuning on final test set              | Separate validation and final testing                       |
| Revised historical data unavailable at forecast time | Maintain point-in-time snapshots                            |

# **Part N: Forecasting Evaluation Metrics**

## **47.72 Forecast error**

\\[ e_t=Y_t-\hat{Y}\_t \\]

The error represents the difference between the actual observation and the predicted observation.

Consider the following example:

| Period   | Actual | Predicted | Error |
| -------- | ------ | --------- | ----- |
| January  | 100    | 95        | 5     |
| February | 120    | 130       | -10   |
| March    | 90     | 100       | -10   |
| April    | 150    | 140       | 10    |

## **47.73 MAE — Mean Absolute Error**

\\[ MAE=\frac{1}{n}\sum\_{i=1}^{n}|Y_i-\hat{Y}\_i| \\]

For our example:

\\[ MAE=\frac{5+10+10+10}{4}=8.75 \\]

MAE is expressed in the same units as the predicted variable.

## **47.74 MSE — Mean Squared Error**

\\[ MSE=\frac{1}{n}\sum\_{i=1}^{n}(Y_i-\hat{Y}\_i)^2 \\]

\\[ MSE=\frac{25+100+100+100}{4}=81.25 \\]

MSE penalizes larger errors more strongly than MAE.

## **47.75 RMSE — Root Mean Squared Error**

\\[ RMSE=\sqrt{MSE} \\]

\\[ RMSE=\sqrt{81.25}=9.01 \\]

RMSE returns the error to the original measurement units.

## **47.76 MAPE — Mean Absolute Percentage Error**

\\[ MAPE=\frac{100}{n}\sum\_{i=1}^{n} \left|\frac{Y_i-\hat{Y}\_i}{Y_i}\right| \\]

MAPE expresses prediction error as a percentage.

For the example dataset, MAPE is approximately 7.78%.

Its major limitation is instability when actual values are zero or close to zero.

## **47.77 WAPE — Weighted Absolute Percentage Error**

\\[ WAPE= \frac{\sum|Y_i-\hat{Y}\_i|} {\sum|Y_i|}\times100 \\]

\\[ WAPE=\frac{35}{460}\times100 =7.61\\% \\]

WAPE is useful for aggregated business forecast evaluation, although it remains undefined when all actual values are zero.

## **47.78 Other important forecasting metrics**

| Metric                       | Purpose                                               |
| ---------------------------- | ----------------------------------------------------- |
| MASE                         | Error scaled relative to a naive forecasting baseline |
| RMSSE                        | Squared-error metric scaled against a baseline        |
| sMAPE                        | Symmetric percentage-error variant                    |
| Forecast bias                | Identify systematic overprediction or underprediction |
| Pinball loss                 | Evaluate quantile forecasts                           |
| Prediction interval coverage | Measure uncertainty calibration                       |
| CRPS                         | Evaluate predictive distributions                     |

MASE is particularly useful when comparing forecasting performance across time series with different scales.

## **47.79 Interactive forecasting metrics calculator**

### **Forecast error calculator**

January prediction

Actual: 100

95

February prediction

Actual: 120

130

March prediction

Actual: 90

100

April prediction

Actual: 150

140

MAE

# **8.75**

RMSE

# **9.01**

MAPE

# **7.78%**

WAPE

# **7.61%**

MSE

# **81.25**

Mean error (actual − predicted)

# **-1.25**

Reset example

## **47.80 Implement forecasting metrics using Python**

```
import numpy as npfrom sklearn.metrics import (    mean_absolute_error,    mean_squared_error)def evaluate_forecast(actual, predicted):    actual = np.asarray(        actual,        dtype=float    )    predicted = np.asarray(        predicted,        dtype=float    )    errors = actual - predicted    nonzero = actual != 0    denominator = np.abs(actual).sum()    return {        "mae": mean_absolute_error(            actual, predicted        ),        "rmse": np.sqrt(            mean_squared_error(                actual, predicted            )        ),
```

The MAPE implementation explicitly excludes zero actual values and labels the resulting metric accordingly.

# **Part O: Forecast Uncertainty**

## **47.81 Why prediction intervals matter**

Suppose a forecasting model predicts next month's revenue to be ₹42 lakh.

Management should also understand how uncertain that prediction is.

### **Illustrative revenue forecast**

Central forecast

Shaded uncertainty range

Conceptual illustration using synthetic values. The shaded range is not estimated from an actual fitted model.

Forecast uncertainty often increases over longer horizons.

## **47.82 Confidence interval vs prediction interval**

| Confidence interval                                       | Prediction interval                              |
| --------------------------------------------------------- | ------------------------------------------------ |
| Uncertainty about an estimated parameter or expected mean | Uncertainty about a future observation           |
| Typically narrower                                        | Typically wider                                  |
| Addresses estimation uncertainty                          | Includes relevant future observation variability |

These terms should not be used interchangeably.

## **47.83 Generate forecast intervals using ARIMA**

```
prediction = fitted.get_forecast(    steps=3)forecast_mean = (    prediction.predicted_mean)interval = prediction.conf_int(    alpha=0.05)print(forecast_mean)print(interval)
```

The resulting forecast intervals depend on the model assumptions and estimation procedure.

Statsmodels' time-series model results support forecasting and uncertainty-related functionality.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://github.com\&sz=32)

GitHub



## **47.84 Quantile forecasting**

A model can forecast different quantiles of the future distribution.

| Quantile | Forecast |
| -------- | -------- |
| P10      | ₹32L     |
| P50      | ₹42L     |
| P90      | ₹52L     |

The P10-to-P90 interval represents a nominal central 80% prediction interval if the forecast is appropriately calibrated.

## **47.85 Pinball loss**

Quantile forecasting can be evaluated using pinball loss:

\\[ L\_\tau(y,\hat y)= \max\left(\tau(y-\hat y),(\tau-1)(y-\hat y)\right) \\]

This allows different quantiles to penalize overprediction and underprediction asymmetrically.

## **47.86 Prediction interval coverage**

Suppose a model produces nominal 90% prediction intervals for 100 future observations.

If 88 actual observations fall inside their predicted intervals:

\\[ Coverage=\frac{88}{100}\times100=88\\% \\]

Coverage should be assessed along with interval width. A model can achieve high coverage simply by producing excessively wide and unhelpful intervals.

# **Part P: Anomaly Detection Fundamentals**

## **47.87 What is anomaly detection?**

Anomaly detection identifies observations or patterns that differ significantly from expected behavior.

Examples:

| Business domain     | Anomaly                              |
| ------------------- | ------------------------------------ |
| Financial analytics | Unexpected expenditure increase      |
| Sales               | Sudden revenue decline               |
| LLM usage           | Extremely high token consumption     |
| Infrastructure      | Unexpected memory spike              |
| Document processing | Increased extraction failures        |
| Billing             | Unexpected subscription transactions |
| Customer analytics  | Sudden decrease in usage             |

An anomaly is a signal requiring interpretation. It is not automatically an error, fraud or operational failure.

## **47.88 Types of anomalies**

**Point anomaly**

A single observation is significantly unusual.

**Contextual anomaly**

A value may be normal globally but unusual at its particular time or context.

**Collective anomaly**

A sequence of observations is unusual as a group.

For your LLM analytics dashboard, high request volume during a weekday may be normal, while the same volume during a typically inactive period might require investigation.

## **47.89 Supervised vs unsupervised anomaly detection**

| Supervised                               | Unsupervised                                | Semi-supervised/novelty detection      |
| ---------------------------------------- | ------------------------------------------- | -------------------------------------- |
| Uses labeled normal and abnormal records | Detects unusual observations without labels | Typically learns normal behavior       |
| Classification models                    | Isolation Forest, LOF                       | One-Class SVM, autoencoders            |
| Requires labeled incidents               | Useful for initial exploration              | Useful for monitoring new observations |

The appropriate technique depends on incident labels, historical data quality and the characteristics of abnormal behavior.

# **Part Q: Statistical Anomaly Detection**

## **47.90 Threshold-based detection**

```
def detect_anomaly(failure_rate):    return failure_rate > 5
```

This method is simple, interpretable and suitable for explicit business policies.

However, fixed thresholds may generate unnecessary alerts when normal workload patterns change.

## **47.91 Z-score anomaly detection**

\\[ Z=\frac{x-\mu}{\sigma} \\]

Suppose historical daily inference costs have:

| Metric              | Value   |
| ------------------- | ------- |
| Historical mean     | ₹10,000 |
| Standard deviation  | ₹2,000  |
| Today's expenditure | ₹18,000 |

\\[ Z=\frac{18000-10000}{2000}=4 \\]

A Z-score of four indicates that the observation is four standard deviations above the historical mean.

## **47.92 Interactive anomaly detector**

### **Z-score anomaly detection**

Historical mean

**₹10,000**

Historical standard deviation

**₹2,000**

Current expenditure

**₹18,000**

Anomaly threshold

**±3.0σ**

Calculated Z-score

# **4.00**

Potential anomaly detected

Normal-distribution illustration. Observations beyond the visible ±4.5σ range are shown at the plot boundary. The threshold is a heuristic, not proof of an incident.

## **47.93 IQR anomaly detection**

IQR stands for Interquartile Range.

\\[ IQR=Q_3-Q_1 \\]

Common potential outlier boundaries:

\\[ Lower=Q_1-1.5IQR \\]

\\[ Upper=Q_3+1.5IQR \\]

Python:

```
q1 = df["revenue"].quantile(0.25)q3 = df["revenue"].quantile(0.75)iqr = q3 - q1lower = q1 - 1.5 * iqrupper = q3 + 1.5 * iqroutliers = df[    (df["revenue"] < lower)    | (df["revenue"] > upper)]
```

IQR is less sensitive to extreme observations than methods based exclusively on mean and standard deviation.

## **47.94 Median Absolute Deviation (MAD)**

MAD is a robust measure of dispersion.

\\[ MAD=Median(|x_i-Median(x)|) \\]

Modified Z-score:

\\[ M_i=\frac{0.6745(x_i-Median(x))}{MAD} \\]

```
import numpy as npvalues = np.array([    100, 105, 98, 110,    102, 108, 250])median = np.median(values)mad = np.median(    np.abs(values - median))if mad > 0:    modified_z = (        0.6745        * (values - median)        / mad    )    anomalies = (        np.abs(modified_z) > 3.5    )
```

The zero-MAD case requires a separate fallback policy.

## **47.95 Rolling anomaly detection**

For real-time monitoring, estimate the expected level from preceding observations.

```
baseline = (    daily_cost.shift(1)    .rolling(30, min_periods=30)    .mean())std = (    daily_cost.shift(1)    .rolling(30, min_periods=30)    .std())z_score = (    daily_cost - baseline) / std.replace(0, np.nan)anomalies = z_score.abs() > 3
```

Using a rolling baseline helps the detector adapt to changes in normal behavior.

For seasonal datasets, compare against an appropriate seasonal baseline rather than treating all days identically.

# **Part R: Machine Learning-Based Anomaly Detection**

## **47.96 Isolation Forest**

Isolation Forest detects unusual observations by measuring how easily they can be isolated through random partitioning.

Normal observations often require more splits to isolate because they exist in dense regions.

Unusual observations may require fewer splits.

Simplified isolation process. Actual Isolation Forest predictions combine many randomized trees.

## **47.97 Implement Isolation Forest**

```
from sklearn.ensemble import IsolationForestfeatures = historical_usage[[    "input_tokens",    "output_tokens",    "latency_ms",    "cost"]]model = IsolationForest(    n_estimators=200,    contamination=0.02,    random_state=42)model.fit(features)new_features = current_usage[[    "input_tokens",    "output_tokens",    "latency_ms",    "cost"]]current_usage["prediction"] = (    model.predict(new_features))current_usage["anomaly"] = (    current_usage["prediction"] == -1)
```

| Prediction | Meaning           |
| ---------- | ----------------- |
| 1          | Inlier            |
| -1         | Potential outlier |

The contamination parameter influences the decision threshold. Setting it to 2% does not establish that precisely 2% of future requests are genuinely abnormal.

Isolation Forest is available through scikit-learn's anomaly detection functionality.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://github.com\&sz=32)

GitHub



## **47.98 Local Outlier Factor (LOF)**

LOF measures how unusual an observation is relative to the density of its surrounding neighborhood.

It is useful when normal data contains multiple groups with different densities.

```
from sklearn.neighbors import LocalOutlierFactormodel = LocalOutlierFactor(    n_neighbors=20,    contamination=0.02)labels = model.fit_predict(features)
```

This default configuration performs outlier detection on the supplied dataset.

For detecting anomalies in new unseen observations:

```
model = LocalOutlierFactor(    n_neighbors=20,    novelty=True,    contamination=0.02)model.fit(training_features)predictions = model.predict(    unseen_features)
```

Scikit-learn distinguishes LOF's outlier-detection mode from its novelty-detection mode.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://scikit-learn.org\&sz=32)

scikit-learn 1.9.1 documentation



## **47.99 One-Class SVM**

One-Class SVM learns a boundary around normal observations.

Observations outside that learned boundary may be classified as unusual.

```
from sklearn.svm import OneClassSVMmodel = OneClassSVM(    kernel="rbf",    nu=0.05,    gamma="scale")model.fit(normal_training_data)predictions = model.predict(    new_data)
```

Feature scaling is generally important for distance- and kernel-based methods such as LOF and One-Class SVM.

## **47.100 Autoencoder-based anomaly detection**

An autoencoder learns to reconstruct its input.

Input features

Encoder

Latent representation

Decoder

Reconstructed input

Calculate reconstruction error

If trained primarily on normal observations, the model may reconstruct normal behavior accurately while producing larger reconstruction errors for unusual behavior.

\\[ ReconstructionError= \frac{1}{n}\sum\_{i=1}^{n}(x_i-\hat{x}\_i)^2 \\]

A threshold can be selected using validation data.

High reconstruction error is an anomaly signal, not conclusive evidence that a record is invalid.

## **47.101 Anomaly detection model comparison**

| Method             | Best suited for                           | Limitation                                   |
| ------------------ | ----------------------------------------- | -------------------------------------------- |
| Threshold          | Explicit business rules                   | Not adaptive                                 |
| Z-score            | Relatively stable numerical distributions | Sensitive to extreme values                  |
| IQR                | Robust univariate outlier detection       | Limited temporal context                     |
| MAD                | Robust deviation detection                | Degenerate when MAD is zero                  |
| Isolation Forest   | Multivariate anomalies                    | Requires thoughtful feature selection        |
| LOF                | Local-density anomalies                   | Sensitive to scaling and neighborhood choice |
| One-Class SVM      | Learning normal boundaries                | Computational and tuning challenges          |
| Autoencoder        | Complex nonlinear patterns                | Training complexity                          |
| Forecast residuals | Time-dependent anomalies                  | Depends on forecast quality                  |

Scikit-learn documents the distinctions and implementations of several novelty and outlier detection techniques.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://scikit-learn.org\&sz=32)

scikit-learn 1.10.0 documentation



# **Part S: Forecast-Based Anomaly Detection**

## **47.102 How does forecasting detect anomalies?**

Instead of comparing today's token consumption against a fixed threshold, predict today's expected token consumption.

Then compare the actual value against the prediction.

Actual usage (K tokens)Expected usage

4080120160200MonTueWedThuFriSatSun

Friday's usage is 200,000 tokens, compared with an expected 125,000 and an illustrative upper prediction boundary of 145,000.

The system should investigate Friday's usage.

The lower weekend usage, however, may be completely normal.

## **47.103 Residual-based anomaly detection**

```
results["residual"] = (    results["actual"]    - results["forecast"])results["anomaly"] = (    (        results["actual"]        > results["upper_bound"]    )    |    (        results["actual"]        < results["lower_bound"]    ))
```

This combines forecasting and anomaly detection into a single monitoring system.

## **47.104 Why prediction intervals are useful for anomalies**

A fixed deviation of 10,000 tokens may be significant for a small organization but irrelevant for a much larger organization.

Prediction intervals provide a context-sensitive threshold.

The system should still account for model calibration, multiple monitored metrics, operational significance and recurring false alerts.

# **Part T: Change-Point Detection and Concept Drift**

## **47.105 What is change-point detection?**

Change-point detection identifies positions where the statistical behavior of a time series changes significantly.

A sustained change in average behavior, rather than a single unusual observation.

Suppose token consumption doubles immediately after introducing a new document-analysis feature and remains at that level.

This may indicate a structural change in normal usage rather than a continuous sequence of unrelated anomalies.

## **47.106 Change-point detection techniques**

| Technique                       | Purpose                                   |
| ------------------------------- | ----------------------------------------- |
| CUSUM                           | Detect accumulated deviations             |
| Page-Hinkley                    | Detect changes in sequential observations |
| PELT                            | Segment historical time series            |
| Binary segmentation             | Identify historical structural changes    |
| Bayesian change-point detection | Estimate change probabilities             |
| ADWIN                           | Detect changes using adaptive windows     |

## **47.107 Python change-point detection**

```
pip install ruptures
```

```
import ruptures as rptimport numpy as npsignal = np.asarray(    historical_values).reshape(-1, 1)algorithm = rpt.Pelt(    model="l2",    min_size=5).fit(signal)change_points = algorithm.predict(    pen=10)print(change_points)
```

The penalty and minimum segment size influence how sensitive the detector is. The returned breakpoints also include the series endpoint.

This is an offline historical segmentation example, not a real-time streaming detector.

## **47.108 What is concept drift?**

Concept drift occurs when the relationship between input features and the target changes over time.

For example, document length may previously have been a strong predictor of latency.

After implementing prompt caching and a faster model, the relationship between document length and latency might change.

A model trained before those changes may become less accurate.

## **47.109 Data drift vs concept drift**

| Data drift                           | Concept drift                                               |
| ------------------------------------ | ----------------------------------------------------------- |
| Input distribution changes           | Input-to-target relationship changes                        |
| Users upload larger documents        | Larger documents no longer produce the same latency pattern |
| Detect using feature monitoring      | Detect using model performance and outcome monitoring       |
| Does not necessarily reduce accuracy | Can degrade predictive performance                          |

Label distribution changes are another relevant type of drift.

## **47.110 Drift monitoring strategy**

Monitor input distributions, forecast residuals, prediction bias, error metrics, uncertainty calibration and business environment changes.

Retraining should follow a documented validation and deployment process rather than automatically replacing the production model whenever a drift signal appears.

# **Part U: Practical Project — LLM Usage and Revenue Forecasting**

## **47.111 Project objective**

Build a predictive analytics engine that forecasts business revenue, LLM token consumption, inference expenditure, document-processing workload and operational backlog.

It should also identify unusual behavior and generate evidence-based explanations using an LLM.

## **47.112 End-to-end implementation with backtesting**

The following example generates a longer synthetic monthly history, compares forecasting models chronologically and forecasts the next three months.

Install:

```
pip install numpy pandas statsmodels scikit-learn
```

Create synthetic historical data:

```
import numpy as npimport pandas as pdrng = np.random.default_rng(42)dates = pd.date_range(    start="2023-01-01",    periods=47,    freq="MS")t = np.arange(len(dates))trend = 25 + 0.5 * tseasonality = (    4 * np.sin(2 * np.pi * t / 12))noise = rng.normal(    loc=0,    scale=1.5,    size=len(dates))revenue = (    trend + seasonality + noise)series = pd.Series(    revenue,    index=dates,    name="revenue_lakh")
```

Unlike the earlier eleven-month example, this dataset contains multiple annual seasonal cycles.

## **47.113 Define candidate forecasting models**

```
from statsmodels.tsa.holtwinters import (    ExponentialSmoothing)from statsmodels.tsa.arima.model import ARIMAdef naive_forecast(train, horizon):    return np.repeat(        train.iloc[-1],        horizon    )def seasonal_naive_forecast(train, horizon):    seasonal_values = (        train.iloc[-12:].to_numpy()    )    return np.resize(        seasonal_values,        horizon    )def holt_winters_forecast(train, horizon):    model = ExponentialSmoothing(        train,        trend="add",        seasonal="add",        seasonal_periods=12,        initialization_method="estimated"    ).fit()
```

## **47.114 Implement rolling-origin evaluation**

```
from sklearn.metrics import (    mean_absolute_error)def backtest(    series,    forecast_function,    initial_window=24,    horizon=3):    results = []    for end in range(        initial_window,        len(series) - horizon + 1,        horizon    ):        train = series.iloc[:end]        actual = series.iloc[            end:end + horizon        ]        predicted = forecast_function(            train,            horizon        )        for timestamp, actual_value, prediction in zip(            actual.index,            actual.to_numpy(),            predicted        ):
```

Each fold forecasts three future months without using actual observations from those three months as inputs.

## **47.115 Compare forecasting models**

```
models = {    "naive": naive_forecast,    "seasonal_naive":        seasonal_naive_forecast,    "holt_winters":        holt_winters_forecast,    "arima": arima_forecast}# Reserve the latest three months for final testing.development = series.iloc[:-3]final_test = series.iloc[-3:]scores = []for name, forecast_function in models.items():    result = backtest(        development,        forecast_function    )    mae = mean_absolute_error(        result["actual"],        result["predicted"]    )    scores.append({        "model": name,        "mae": mae    })
```

Illustrative model comparison:

| Model          | Hypothetical backtest MAE |
| -------------- | ------------------------- |
| Holt-Winters   | ₹2.1L                     |
| Seasonal naive | ₹3.4L                     |
| ARIMA          | ₹4.2L                     |
| Naive          | ₹4.8L                     |

These scores are examples of what a model leaderboard could look like; they are not measured outputs from executing the supplied code.

## **47.116 Evaluate the selected model**

```
best_model_name = (    leaderboard.iloc[0]["model"])best_forecaster = models[    best_model_name]test_predictions = best_forecaster(    development,    horizon=3)test_mae = mean_absolute_error(    final_test,    test_predictions)print("Selected model:", best_model_name)print("Final test MAE:", test_mae)
```

The final test period must not be used repeatedly to tune or select models.

## **47.117 Generate production forecasts**

After the selected model satisfies your evaluation criteria:

```
future_predictions = best_forecaster(    series,    horizon=3)future_dates = pd.date_range(    start=(        series.index[-1]        + pd.offsets.MonthBegin(1)    ),    periods=3,    freq="MS")forecast_df = pd.DataFrame({    "month": future_dates,    "predicted_revenue_lakh":        future_predictions})print(forecast_df)
```

The application can store this output in PostgreSQL, display it in Plotly and include it in automated MIS reports.

# **Part V: Predicting LLM Quota Exhaustion**

This is especially relevant to your existing subscription, billing and token-allocation features.

## **47.118 Basic token quota forecasting**

Suppose an organization has:

| Metric                           | Value      |
| -------------------------------- | ---------- |
| Total allocated tokens           | 10 million |
| Tokens consumed                  | 6 million  |
| Remaining tokens                 | 4 million  |
| Average daily usage              | 500,000    |
| Days remaining in billing period | 20         |

Estimated time until exhaustion:

\\[ DaysToExhaustion= \frac{RemainingTokens}{AverageDailyUsage} \\]

\\[ =\frac{4000000}{500000}=8\text{ days} \\]

Estimated demand for the remaining period is 10 million tokens, indicating a potential shortfall of 6 million tokens.

## **47.119 Interactive token quota forecasting**

### **LLM token quota predictor**

Total allocated tokens

**10M**

Quota already consumed

**60%**

Expected daily usage

**0.50M tokens**

Days until quota reset

**20 days**

Remaining quota

# **4.00M**

Estimated exhaustion

# **8.0 days**

Projected additional demand

# **10.00M**

Potential quota shortfall

# **6.00M**

Current quota utilization

**60%**

**Automated insight**

At the assumed usage rate, the organization could exhaust its available quota before the next reset. Estimated unmet demand is 6.00 million tokens.

Illustrative constant-rate projection. A production implementation should account for separate plan and add-on quotas, expiry dates, pooling rules, changing usage and forecast uncertainty.

## **47.120 Advanced quota forecasting**

A production forecasting service could incorporate daily usage trends, weekly seasonality, organization size, subscription renewals, historical growth, application-module usage and scheduled batch workloads.

For quota exhaustion, a probabilistic forecasting model could estimate the likelihood that cumulative future demand exceeds the remaining allocation before the next reset.

This is more informative than a single estimated exhaustion date.

# **Part W: Predictive Analytics Beyond Time Series**

## **47.121 Customer churn prediction**

Not every predictive problem is a forecasting problem.

Customer churn prediction is commonly formulated as binary classification.

```
Target:

0 = Customer remains subscribed
1 = Customer churns within a defined future window
```

Potential features include recent activity, usage frequency, changes in request volume, subscription history, product engagement and authorized support-interaction data.

## **47.122 Classification models**

| Model               | Purpose                            |
| ------------------- | ---------------------------------- |
| Logistic Regression | Interpretable probability baseline |
| Decision Tree       | Rule-like classification           |
| Random Forest       | Ensemble classification            |
| XGBoost             | Gradient-boosted classification    |
| Neural Network      | Complex nonlinear relationships    |
| Survival analysis   | Estimate time until an event       |

## **47.123 Logistic regression example**

```
from sklearn.linear_model import (    LogisticRegression)model = LogisticRegression(    max_iter=1000)model.fit(    X_train,    y_train)churn_probability = (    model.predict_proba(X_test)[:, 1])
```

For business use, define a precise prediction window and evaluate using temporally appropriate splits.

## **47.124 Classification evaluation metrics**

| Metric      | Meaning                                                            |
| ----------- | ------------------------------------------------------------------ |
| Accuracy    | Fraction of correct predictions                                    |
| Precision   | Fraction of predicted churn events that are actual churn           |
| Recall      | Fraction of actual churn events detected                           |
| F1          | Harmonic mean of precision and recall                              |
| ROC-AUC     | Ranking performance across thresholds                              |
| PR-AUC      | Precision-recall performance, useful for rare outcomes             |
| Brier score | Quality of predicted probabilities                                 |
| Calibration | Agreement between predicted probabilities and observed frequencies |

If only 2% of customers churn, predicting that nobody churns produces 98% accuracy but is practically useless for detecting churn.

# **Part X: Evaluating Anomaly Detection Systems**

## **47.125 Confusion matrix**

Suppose an anomaly detection system monitors 10,000 LLM requests.

There are 100 verified anomalous requests.

The detector produces the following results:

Precision:

\\[ \frac{80}{80+120}=40\\% \\]

Recall:

\\[ \frac{80}{80+20}=80\\% \\]

F1:

\\[ \frac{2\times0.4\times0.8}{0.4+0.8}=53.33\\% \\]

Accuracy:

\\[ \frac{80+9780}{10000}=98.6\\% \\]

Despite achieving 98.6% accuracy, 60% of the generated anomaly alerts are false positives.

This demonstrates why accuracy alone is insufficient.

## **47.126 Business-oriented evaluation metrics**

| Metric                      | Why it matters                      |
| --------------------------- | ----------------------------------- |
| Alert precision             | Avoid unnecessary investigations    |
| Incident recall             | Avoid missing important problems    |
| False alerts per day        | Measure operational workload        |
| Mean time to detection      | Identify problems quickly           |
| Detection delay             | Measure latency from incident onset |
| Cost per investigation      | Evaluate financial efficiency       |
| Critical incident miss rate | Evaluate high-impact failures       |
| Alert duplication rate      | Prevent alert fatigue               |
| Business impact detected    | Prioritize meaningful incidents     |

For temporal incidents, evaluate both observation-level and incident-level detection. Ten alerts about the same outage should not automatically count as ten independently detected incidents.

# **Part Y: Integrating Forecasting with AI Agents**

## **47.127 Why combine forecasting models and LLMs?**

Forecasting models produce numerical predictions. LLMs can understand user intent, select approved analytical tools and communicate results.

Suppose a manager asks:

**"Will our current infrastructure be sufficient to handle next month's document-processing workload?"**

The agent might retrieve historical demand, forecast future workload, retrieve processing capacity, simulate backlog growth, evaluate uncertainty and generate an explanation.

## **47.128 Forecasting agent architecture**

**User question or scheduled monitoring trigger**

**LLM Supervisor Agent**

Understand analytical intent and select tools

Forecast Tool

Future demand and usage

Anomaly Tool

Unusual business events

Capacity Tool

Worker and infrastructure limits

Scenario Tool

Evaluate alternatives

**Evidence and result validation**

Forecast horizon, numerical accuracy and uncertainty

**Business recommendation**

Dashboard, report, alert or approved investigation

## **47.129 Define forecasting tool arguments**

```
from typing import Literalfrom pydantic import (    BaseModel,    Field,    ConfigDict)class ForecastRequest(BaseModel):    model_config = ConfigDict(        extra="forbid"    )    metric: Literal[        "revenue",        "token_usage",        "inference_cost",        "document_volume"    ]    frequency: Literal[        "daily",        "weekly",        "monthly"    ]    horizon: int = Field(        ge=1,        le=90    )
```

The authorized organization identity should be passed separately from the authenticated backend context.

The LLM should not control the scope of its own database permissions.

## **47.130 Structured forecast output**

```
{
  "metric": "monthly_revenue",
  "unit": "INR_lakh",
  "model": "holt_winters",
  "forecast_generated_at": "2026-12-01",
  "history_end": "2026-11-30",
  "forecast": [
    {
      "period": "2026-12",
      "prediction": 42,
      "lower_bound": 32,
      "upper_bound": 52
    },
    {
      "period": "2027-01",
      "prediction": 45,
      "lower_bound": 33,
      "upper_bound": 57
    }
  ],
  "interval_level": 0.8,
  "evaluation": {
    "mae": 2.1
  },
  "limitations": [
    "Future pricing changes are unknown",
    "The forecast assumes broadly similar business conditions"
  ]
}
```

These are synthetic illustrative forecast values.

## **47.131 Prompt for a forecasting agent**

```
You are a predictive business analytics assistant.

Use approved forecasting tools to estimate
future business outcomes.

Rules:

1. Never invent forecast values.
2. Use the forecast tool's numerical outputs.
3. Preserve periods, units and metric definitions.
4. Explain uncertainty and prediction intervals.
5. Distinguish predictions from verified facts.
6. Report insufficient historical data.
7. Do not claim that predictions are guaranteed.
8. Distinguish scenario simulations from forecasts.
9. Recommend investigations based on evidence.
10. Require authorization for consequential actions.
```

# **Part Z: Production Forecasting and MLOps**

## **47.132 Forecasting model lifecycle**

**Historical data ingestion**

Collect time-indexed business observations

**Feature engineering**

Generate lag, rolling and calendar features

**Model training**

Fit statistical and ML forecasting models

**Backtesting**

Compare against chronological baselines

**Model selection**

Select according to approved evaluation criteria

**Model registration**

Store model, configuration and evaluation metadata

**Forecast generation**

Produce future point and interval estimates

**Production monitoring**

Compare forecasts with actual outcomes

**Drift evaluation**

Investigate degradation and retrain when justified

## **47.133 Forecast versioning**

A forecast should remain reproducible after additional actual data arrives.

Store important metadata.

| Field                  | Purpose                      |
| ---------------------- | ---------------------------- |
| Forecast ID            | Unique prediction artifact   |
| Organization ID        | Tenant ownership             |
| Metric ID              | Standardized business metric |
| Model version          | Model reproducibility        |
| Training snapshot      | Historical data identity     |
| Forecast origin        | Information cutoff date      |
| Target period          | Predicted time period        |
| Predicted value        | Central estimate             |
| Lower and upper bounds | Forecast uncertainty         |
| Feature version        | Reproduce preprocessing      |
| Evaluation score       | Historical model quality     |
| Created time           | Audit history                |

## **47.134 Model registry**

A model registry manages trained model artifacts, evaluation results, versions and deployment status.

Tools such as MLflow can support model tracking and registration.

For a simpler implementation, versioned model artifacts in S3 and metadata in PostgreSQL may be sufficient.

## **47.135 Batch vs real-time inference**

| Batch inference                       | Real-time inference                |
| ------------------------------------- | ---------------------------------- |
| Scheduled prediction generation       | Prediction on demand               |
| Useful for monthly revenue            | Useful for request-level anomalies |
| Predict many series together          | Low-latency individual prediction  |
| Store results for dashboard retrieval | Return results immediately         |
| Celery or scheduled workers           | FastAPI inference endpoint         |

## **47.136 Champion-challenger strategy**

A champion is the currently approved production forecasting model.

A challenger is a candidate alternative evaluated against the champion.

For example:

```
Champion: Seasonal naive

Challenger 1: Holt-Winters
Challenger 2: SARIMA
Challenger 3: XGBoost
Challenger 4: Foundation forecasting model
```

A challenger replaces the champion only if it satisfies your quality, reliability and operational acceptance criteria.

## **47.137 Hierarchical forecasting**

Suppose you forecast revenue separately for West, South and North.

The individual forecasts should ideally reconcile with the overall company forecast.

```
Company revenue
       |
       +-- West
       +-- South
       +-- North
```

Common approaches include bottom-up forecasting, top-down forecasting and forecast reconciliation.

This is useful for forecasting token usage by organization, team, module and model while preserving meaningful aggregate totals.

# **Part AA: Interactive Predictive Business Intelligence Dashboard**

The following educational demonstration combines historical trends, future forecasts, uncertainty, anomaly detection and automated business insights.

## **Predictive Business Intelligence**

Forecasting and anomaly monitoring workspace

Business metricRevenue

Forecast methodTrend

Forecast horizon

**3 months**

November actual

# **₹35.0L**

December forecast

# **₹49.4L**

Historical baseline deviation

# **-19.4%**

Next 3 months total

# **₹155.0L**

Scenario bands

Anomaly markers

Historical

Forecast

Potential anomaly

**Forecast results**

| Period  | Forecast | Scenario range |
| ------- | -------- | -------------- |
| Dec     | ₹49.4L   | 42.0–56.9      |
| Jan '27 | ₹51.7L   | 40.7–62.6      |
| Feb     | ₹53.9L   | 39.9–67.9      |

No configured deviation alert

November revenue was 19.4% below the preceding five-month average.

Continue monitoring historical changes and forecast residuals.

**Forecast interpretation**

Using the selected trend method, the next month's illustrative forecast is ₹49.4L.

Synthetic data and deterministic educational forecasting. Scenario bands are heuristic ranges, not calibrated statistical prediction intervals. The trend method extrapolates a simple pre-November historical trend; no live model training or LLM inference is involved. Copy forecast CSV

# **Part AB: Proposed Predictive Analytics Project Architecture**

## **47.138 Project folder structure**

```
ai_business_analyst/
│
├── ingestion/
│   ├── database.py
│   ├── excel_loader.py
│   └── api_loader.py
│
├── forecasting/
│   ├── preprocessing.py
│   ├── features.py
│   ├── baselines.py
│   ├── arima.py
│   ├── exponential_smoothing.py
│   ├── prophet_model.py
│   ├── xgboost_model.py
│   ├── foundation_models.py
│   ├── backtesting.py
│   ├── evaluation.py
│   └── model_selection.py
│
├── anomaly_detection/
│   ├── thresholds.py
│   ├── statistical.py
│   ├── isolation_forest.py
│   ├── residual_detector.py
│   ├── change_points.py
│   └── drift_monitor.py
│
├── predictive_models/
│   ├── churn.py
│   └── capacity.py
│
├── agents/
│   ├── forecasting_agent.py
│   ├── anomaly_agent.py
│   ├── decision_agent.py
│   ├── tools.py
│   └── prompts.py
│
├── model_registry/
├── dashboards/
├── reporting/
├── workers/
├── api/
├── tests/
└── evaluations/
```

## **47.139 Technology selection**

| Requirement                   | Technology                           |
| ----------------------------- | ------------------------------------ |
| Time-series preprocessing     | Pandas, NumPy                        |
| Statistical modeling          | Statsmodels                          |
| Business-oriented forecasting | Prophet                              |
| Machine learning              | Scikit-learn, XGBoost                |
| Neural networks               | PyTorch or TensorFlow                |
| Foundation forecasting        | Chronos, TimesFM                     |
| Change-point detection        | Ruptures                             |
| Online learning and drift     | River                                |
| Model tracking                | MLflow                               |
| Database                      | PostgreSQL                           |
| Model storage                 | Amazon S3                            |
| Inference APIs                | FastAPI                              |
| Visualization                 | Plotly and Streamlit                 |
| Background predictions        | Celery or SQS workers                |
| AI interpretation             | Claude and approved analytical tools |
| Monitoring                    | CloudWatch and OpenTelemetry         |

You do not need every library to build a good portfolio project.

Start with seasonal naive forecasting, exponential smoothing, ARIMA, rolling anomaly detection and Isolation Forest. Add advanced neural forecasting only when it provides measurable benefits.

# **Part AC: Application to Your Existing AI Projects**

| Your project                  | Predictive analytics application               |
| ----------------------------- | ---------------------------------------------- |
| Interact                      | Predict document-analysis latency              |
| Ask                           | Forecast daily user requests                   |
| Draft                         | Detect unusual output-token consumption        |
| LLM usage dashboard           | Forecast RPM, TPM and expenditure              |
| Billing system                | Predict quota exhaustion                       |
| Subscription management       | Predict customer churn                         |
| Claude batch processing       | Estimate workload completion                   |
| Judicial ingestion            | Forecast document-processing throughput        |
| OCR pipeline                  | Predict likely extraction failures             |
| Nemotron extraction           | Forecast processing costs                      |
| JSON validation               | Detect unusual parsing failure rates           |
| OpenSearch indexing           | Forecast pending indexing backlog              |
| Contract Lifecycle Management | Analyze renewal patterns                       |
| Litigation Management         | Forecast operational workload                  |
| OfflineLM                     | Estimate local inference resource requirements |
| AI Business Analyst           | Revenue, expense and operational forecasting   |

## **47.140 Predicting document-processing completion**

Suppose you have one million documents remaining and a sustainable processing throughput of 10,000 documents per hour.

\\[ EstimatedDuration= \frac{1000000}{10000}=100\text{ hours} \\]

A realistic predictive model should also incorporate document complexity, OCR frequency, retries, provider quotas, worker availability and downtime.

## **47.141 Forecasting inference expenditure**

Your usage system can forecast input and output token consumption separately for each model.

\\[ Cost= \frac{InputTokens}{10^6}P\_{input} + \frac{OutputTokens}{10^6}P\_{output} \\]

Where the prices represent the configured provider rates per million tokens.

Production cost forecasting should also account for applicable caching prices, batch discounts, provider-specific token categories and pricing changes.

# **Part AD: Important Interview Questions and Answers**

| Interview question                      | Interview-ready answer                                                                                                  |
| --------------------------------------- | ----------------------------------------------------------------------------------------------------------------------- |
| What is predictive analytics?           | Using historical data and models to estimate unknown or future outcomes.                                                |
| What is time-series forecasting?        | Predicting future observations using time-indexed historical information.                                               |
| What is a forecast horizon?             | The number of future periods being predicted.                                                                           |
| What is a lookback window?              | Historical observations used as model inputs.                                                                           |
| What is trend?                          | Long-term movement in a time series.                                                                                    |
| What is seasonality?                    | A recurring pattern at a predictable frequency.                                                                         |
| What is stationarity?                   | Statistical properties remaining stable under a defined stationarity assumption.                                        |
| What is differencing?                   | Calculating changes between observations to help address non-stationarity.                                              |
| What is autocorrelation?                | Correlation between observations and their earlier values.                                                              |
| ACF vs PACF?                            | Overall lag correlation versus correlation after controlling for intermediate lags.                                     |
| What is the ADF test?                   | A statistical test of the unit-root null hypothesis.                                                                    |
| What is naive forecasting?              | Predicting using the latest observed value.                                                                             |
| What is seasonal naive forecasting?     | Predicting using the corresponding previous seasonal observation.                                                       |
| What is a moving average?               | The average of a defined window of observations.                                                                        |
| What is exponential smoothing?          | Forecasting that assigns decreasing weights to older observations.                                                      |
| What does alpha represent?              | The smoothing parameter controlling responsiveness.                                                                     |
| What is Holt's method?                  | Exponential smoothing with level and trend components.                                                                  |
| What is Holt-Winters?                   | Exponential smoothing with level, trend and seasonality.                                                                |
| What is ARIMA?                          | Autoregressive Integrated Moving Average.                                                                               |
| What are p, d and q?                    | Autoregressive order, differencing order and moving-average order.                                                      |
| ARIMA vs SARIMA?                        | SARIMA includes explicit seasonal components.                                                                           |
| What is SARIMAX?                        | Seasonal ARIMA with support for external explanatory variables.                                                         |
| What is Prophet?                        | A forecasting framework modeling trend, seasonality and event effects.                                                  |
| What is a lag feature?                  | A historical observation used as a predictive feature.                                                                  |
| What is a rolling feature?              | A statistic calculated over a historical observation window.                                                            |
| What is data leakage?                   | Using information unavailable at actual prediction time.                                                                |
| Why avoid random time-series splitting? | It can train on future information while evaluating historical predictions.                                             |
| What is walk-forward validation?        | Repeatedly training on earlier observations and forecasting later ones.                                                 |
| What is recursive forecasting?          | Using previous predictions as inputs for subsequent predictions.                                                        |
| What is direct forecasting?             | Training models for specific forecast horizons.                                                                         |
| What is LSTM?                           | A recurrent neural architecture with gated memory mechanisms.                                                           |
| What is GRU?                            | A gated recurrent architecture using update and reset gates.                                                            |
| What is a time-series foundation model? | A pretrained model designed to generalize across forecasting datasets.                                                  |
| What is zero-shot forecasting?          | Forecasting a new series without task-specific model fitting.                                                           |
| What is MAE?                            | Average absolute prediction error.                                                                                      |
| What is RMSE?                           | Square root of average squared prediction error.                                                                        |
| What is MAPE?                           | Average absolute percentage error.                                                                                      |
| What is WAPE?                           | Total absolute error divided by total absolute actual values.                                                           |
| Why is MAPE problematic near zero?      | Small denominators can produce extremely large or undefined errors.                                                     |
| What is a prediction interval?          | An estimated uncertainty range for future observations.                                                                 |
| What is quantile forecasting?           | Predicting specified quantiles of a future outcome distribution.                                                        |
| What is anomaly detection?              | Identifying observations or patterns differing from expected behavior.                                                  |
| What is a contextual anomaly?           | An observation that is unusual within a particular context.                                                             |
| What is a Z-score?                      | Deviation from the mean expressed in standard-deviation units.                                                          |
| What is IQR?                            | Difference between the third and first quartiles.                                                                       |
| What is MAD?                            | Median Absolute Deviation from the median.                                                                              |
| What is Isolation Forest?               | An anomaly detector based on randomized isolation of observations.                                                      |
| What is LOF?                            | Local Outlier Factor, measuring unusual local density.                                                                  |
| What is One-Class SVM?                  | A method for learning boundaries of normal observations.                                                                |
| How do autoencoders detect anomalies?   | By identifying unusually high reconstruction errors.                                                                    |
| What is change-point detection?         | Detecting structural changes in statistical behavior.                                                                   |
| What is concept drift?                  | Changes in the relationship between inputs and target outcomes.                                                         |
| What is data drift?                     | Changes in the input-data distribution.                                                                                 |
| What is hierarchical forecasting?       | Forecasting related aggregated and disaggregated time series.                                                           |
| What is forecast reconciliation?        | Making related forecasts consistent across aggregation levels.                                                          |
| What is a champion-challenger model?    | Evaluating candidate models against an approved production model.                                                       |
| What is probabilistic forecasting?      | Estimating a distribution or uncertainty about future outcomes.                                                         |
| Can an LLM replace forecasting models?  | An LLM can orchestrate and explain forecasts, but numerical predictions should come from validated forecasting methods. |

# **Part AE: Scenario-Based Interview Questions**

## **Scenario 1: How would you forecast revenue for the next six months?**

**Suggested answer:**

I would collect sufficient historical monthly revenue data, validate its completeness and analyze trend, seasonality and structural changes.

I would establish naive and seasonal naive baselines and compare them with models such as Holt-Winters, ARIMA or SARIMA using rolling-origin backtesting.

I would select the model based on appropriate forecasting metrics, uncertainty calibration and business requirements.

Finally, I would expose forecasts through an API, visualize expected values and prediction intervals, and use an LLM to generate evidence-based management commentary.

## **Scenario 2: How would you detect an unexpected increase in LLM expenditure?**

I would calculate expected expenditure using historical usage, seasonality and workload characteristics.

I would apply rolling statistical detectors or forecast-residual anomaly detection, followed by a targeted investigation of request volume, model mix, token consumption, caching and retries.

The final alert would include verified contributing factors and distinguish legitimate workload growth from potential inefficiencies.

## **Scenario 3: Your forecasting model has 99% training accuracy but performs poorly in production**

I would investigate overfitting, data leakage, improper validation, distribution changes and concept drift.

I would ensure the model is evaluated using chronological backtesting and that every input feature is available at prediction time.

I would compare its performance against simple baselines and retrain or simplify the model as appropriate.

## **Scenario 4: Your company has only six months of revenue data**

I would avoid fitting unnecessarily complex annual seasonal models.

I would start with simple baselines, exponential smoothing and carefully documented scenario analysis.

A pretrained forecasting model may also be evaluated, but I would communicate that limited historical data restricts the reliability of the predictions.

## **Scenario 5: How would you forecast when an organization will exhaust its token quota?**

I would retrieve the organization's authorized allocation, consumed tokens, quota expiry and billing-cycle rules.

I would forecast future daily usage and accumulate the expected consumption until the remaining allocation is exhausted.

For improved decision support, I would estimate the probability of exhaustion before the next reset rather than presenting only a single date.

## **Scenario 6: Why not use LSTM for every forecasting problem?**

LSTM requires appropriate training data, model tuning and computational resources.

Simple statistical models can perform better for smaller datasets or stable seasonal patterns.

I would select models using actual out-of-sample results, inference latency, interpretability and maintenance requirements.

## **Scenario 7: Your anomaly detection system identifies thousands of normal requests as unusual**

I would review false-positive rates, contamination settings, feature scaling, segmentation and seasonal baselines.

I would evaluate detectors against reviewed incident data and introduce materiality thresholds, alert deduplication and cooldowns.

The objective is to detect meaningful operational incidents rather than simply maximize the number of detected outliers.

## **Scenario 8: How would you detect unusual latency in your document-interaction application?**

I would consider request context such as document length, input and output tokens, model, retrieval duration and batch-processing mode.

I could predict expected latency using historical requests and detect unusually large residuals.

This would be more informative than using the same latency threshold for every document and model.

## **Scenario 9: How would you handle concept drift?**

I would monitor input distributions, forecast errors, bias and prediction interval coverage.

When a significant change is detected, I would investigate the cause, train a challenger model on appropriate historical data and compare it against the existing production model.

A new model would be deployed only after satisfying validation requirements.

## **Scenario 10: How would you integrate predictive analytics into an AI agent?**

I would expose forecasting, anomaly detection and scenario analysis as structured tools.

The agent would interpret the user's requirement, retrieve authorized data, select appropriate analytical operations and explain verified results.

The predictive models would remain responsible for numerical predictions, while the LLM would orchestrate the investigation and communicate uncertainty.

# **Part AF: Interview-Ready Project Explanation**

You could describe the predictive analytics capabilities of your proposed AI Business Analyst project as follows:

> I am designing an AI-powered business intelligence platform that combines conversational analytics, proactive business insights, forecasting and anomaly detection.
>
> The forecasting engine supports statistical and machine learning approaches such as exponential smoothing, ARIMA and XGBoost. I would evaluate models using chronological backtesting, MAE, RMSE and appropriate business-specific metrics.
>
> The anomaly detection engine uses statistical thresholds, rolling baselines, Isolation Forest and forecast residuals to identify unusual business or operational behavior.
>
> These models are exposed as approved analytical tools that an LLM-based agent can invoke to investigate business questions, explain predictions and recommend further actions.
>
> The architecture also considers uncertainty estimation, data leakage, model versioning, drift monitoring, secure database access and automated MIS reporting.
>
> This allows management to move beyond historical reporting towards proactive and predictive decision support.

Present these capabilities as a proposed design until you have implemented and evaluated them.

# **Revision Cheat Sheet**

| Requirement                         | Concept or technique        |
| ----------------------------------- | --------------------------- |
| Predict future business performance | Forecasting                 |
| Predict future customer behavior    | Predictive classification   |
| Understand historical patterns      | Time-series analysis        |
| Detect recurring behavior           | Seasonality                 |
| Remove changing level               | Differencing                |
| Test for unit root                  | ADF                         |
| Analyze historical dependencies     | ACF and PACF                |
| Simple forecasting baseline         | Naive forecast              |
| Seasonal baseline                   | Seasonal naive              |
| Smooth recent observations          | Moving average              |
| Weight recent observations          | Exponential smoothing       |
| Model trend                         | Holt                        |
| Model trend and seasonality         | Holt-Winters                |
| Statistical forecasting             | ARIMA                       |
| Seasonal statistical forecasting    | SARIMA                      |
| Calendar-based forecasting          | Prophet                     |
| Historical ML features              | Lags and rolling statistics |
| Nonlinear forecasting               | XGBoost                     |
| Sequential neural modeling          | LSTM and GRU                |
| Pretrained forecasting              | Chronos and TimesFM         |
| Prevent unrealistic evaluation      | Chronological splitting     |
| Evaluate across multiple periods    | Walk-forward validation     |
| Absolute forecast error             | MAE                         |
| Penalize large forecast errors      | RMSE                        |
| Percentage forecast error           | MAPE and WAPE               |
| Estimate uncertainty                | Prediction intervals        |
| Predict distributions               | Quantile forecasting        |
| Detect unusual observations         | Anomaly detection           |
| Standardized deviation              | Z-score                     |
| Robust univariate outliers          | IQR and MAD                 |
| Multivariate anomaly detection      | Isolation Forest            |
| Local-density anomaly detection     | LOF                         |
| Normal behavior boundary            | One-Class SVM               |
| Reconstruction-based detection      | Autoencoder                 |
| Time-dependent anomalies            | Forecast residuals          |
| Structural changes                  | Change-point detection      |
| Changing predictive relationships   | Concept drift               |
| Consistent hierarchical totals      | Forecast reconciliation     |
| Model lifecycle management          | MLOps                       |
| Intelligent forecast interpretation | LLM analytical agent        |

**Official learning resources:** [Forecasting: Principles and Practice](https://otexts.com/fpp3/?utm_source=chatgpt.com), [Statsmodels](https://www.statsmodels.org/?utm_source=chatgpt.com), [Scikit-learn](https://scikit-learn.org/?utm_source=chatgpt.com), [Prophet](https://facebook.github.io/prophet/?utm_source=chatgpt.com) and [TimesFM](https://github.com/google-research/timesfm?utm_source=chatgpt.com).

All business datasets, predictions, example model scores and operational thresholds in this lesson are illustrative. The Python snippets have not been independently executed here. Actual model selection requires sufficient historical data, realistic backtesting and production validation.

# **Preparation Progress**

Overall interview preparation

# **97.92%**

47 of 48 topics completed

**Only 1 topic remaining**

Phase 1: AI and Automation

**17/17**

Phase 2: Python Development

**17/17**

Phase 3: Dashboard and MIS

**13/14**

# **Next: Topic 48 — End-to-End AI-Powered MIS and Business Automation System**

This will be our **final topic**, combining the concepts from all 47 previous lessons into a complete production-oriented AI engineering project.

| Upcoming concept           | What you will learn                             |
| -------------------------- | ----------------------------------------------- |
| Business problem statement | Define the actual business requirements         |
| Complete system design     | Architecture from data ingestion to AI insights |
| Data connectors            | Excel, CSV, databases and APIs                  |
| ETL pipeline               | Automated data collection and transformation    |
| Data quality engine        | Validation and reconciliation                   |
| Database architecture      | Fact tables, dimensions and analytical storage  |
| Semantic layer             | Standardized business metrics                   |
| KPI engine                 | Deterministic business calculations             |
| Interactive dashboards     | Executive and operational analytics             |
| Conversational BI          | Natural-language business analysis              |
| Text-to-SQL                | Secure analytical database access               |
| AI agents                  | Tool orchestration and automated investigations |
| Agent memory               | Multi-turn analytical context                   |
| Predictive analytics       | Revenue and operational forecasting             |
| Anomaly detection          | Automatic monitoring                            |
| Decision support           | Recommendations and what-if scenarios           |
| Report generation          | Automated Excel, PDF and HTML                   |
| Workflow automation        | Scheduled and event-driven execution            |
| Human approvals            | Controlled business actions                     |
| Security                   | RBAC, tenant isolation and guardrails           |
| Optimization               | Caching, parallel processing and cost controls  |
| Evaluation                 | LLM, agent and predictive model evaluations     |
| Deployment                 | Docker, AWS and CI/CD                           |
| Observability              | Logs, metrics and tracing                       |
| Portfolio presentation     | Demonstrate the project in an interview         |
| System design questions    | Complete interview-ready answers                |
| Final revision             | Connecting all 48 topics                        |

**Say Next to complete Topic 48 and finish the entire AI Engineer interview preparation roadmap.**

This may or may not be related to the current task.
