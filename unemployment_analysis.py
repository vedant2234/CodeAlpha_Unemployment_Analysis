import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


df_rate = pd.read_csv("Unemployment_Rate_upto_11_2020.csv")


df_rate.columns = df_rate.columns.str.strip()


df_rate['Date'] = pd.to_datetime(df_rate['Date'], dayfirst=True)


df_rate = df_rate.sort_values('Date')


plt.figure(figsize=(10, 5))
plt.plot(df_rate['Date'], df_rate['Estimated Unemployment Rate (%)'])
plt.title("Unemployment Rate in India Over Time")
plt.xlabel("Year")
plt.ylabel("Unemployment Rate (%)")
plt.show()


covid_data = df_rate[df_rate['Date'].dt.year == 2020]

plt.figure(figsize=(10, 5))
plt.plot(
    covid_data['Date'],
    covid_data['Estimated Unemployment Rate (%)']
)
plt.title("Impact of Covid-19 on Unemployment in India")
plt.xlabel("Month")
plt.ylabel("Unemployment Rate (%)")
plt.show()


df_state = pd.read_csv("Unemployment in India.csv")
df_state.columns = df_state.columns.str.strip()

plt.figure(figsize=(10, 6))
sns.barplot(
    data=df_state,
    x='Estimated Unemployment Rate (%)',
    y='Region'
)
plt.title("State-wise Unemployment Rate in India")
plt.show()
plt.show(block=True)

