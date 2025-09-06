import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import yfinance as yf

#Get dataset
df = yf.download("MSFT", start="2010-01-01")
print(df.tail())

#Simulation parameters
num_simulations = 1000
forecast_days = 30

#initialize simulation array with all zeros
simulations = np.zeros((num_simulations, forecast_days))

#Get last adjusted close price
last_price = df[('Close', 'MSFT')].iloc[-1]

#Get daily returns and remove NaN values
daily_returns = df[('Close', 'MSFT')].pct_change().dropna().values


#Loop through the number of simulations to forecast future returns of the S&P 500
for i in range(num_simulations):
    #get random daily returns of size forecast_days and return its cumulative return
    #return an array of size forecast_days that contains randomly selected daily returns and calculate the cumulative returns
    cumulative_returns = np.random.choice(daily_returns, size=forecast_days, replace=True).cumsum()

    #get the simulations with the random cumulative returns
    simulations[i,:] = last_price * (1 + cumulative_returns)

#Calculate probability that the price exceeds $450 by the end of the 30 day period
sum = 0
for i in range(num_simulations):
    if simulations[i,-1] > 500:
        sum += 1
probability = sum / num_simulations
print("Probability price will exceed $450 in nex 30 days",probability)


#Plot the simulations
plt.figure(figsize=(10, 6))
for i in range(num_simulations):
    #plot each simulation
    plt.plot(simulations[i], alpha=0.25)
plt.title('Monte Carlo Simulation of MSFT')
plt.xlabel('Days')
plt.ylabel('Price')
plt.show()