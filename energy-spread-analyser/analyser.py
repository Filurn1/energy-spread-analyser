import yfinance as yf
import matplotlib.pyplot as plt
import numpy as np

gas = yf.download("NG=F", period="2y", progress=False)["Close"]

heat_rate = 7.5
gas_vals = gas.values.flatten()
noise = np.random.normal(0, 5, len(gas_vals))
electricity_price = (gas_vals * heat_rate) + 20 + noise
spark_spread = electricity_price - (gas_vals * heat_rate)

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8))

ax1.plot(gas.index, electricity_price, color="orange", label="Electricity")
ax1.plot(gas.index, electricity_price, color="orange", label="Electricity")
ax1.plot(gas.index, gas_vals * heat_rate, color="blue", label="Gas Cost")
ax1.set_ylabel("Price")
ax1.legend()

ax2.plot(gas.index, spark_spread, color="green")
ax2.axhline(y=0, color="red", linestyle="--", label="Break-even")
ax2.fill_between(gas.index, spark_spread, 0,
                 where=spark_spread > 0, color="green", alpha=0.3, label="Profit")
ax2.fill_between(gas.index, spark_spread, 0,
                 where=spark_spread < 0, color="red", alpha=0.3, label="Loss")
ax2.set_title("Spark Spread — Green = profitable to run plant, Red = not")
ax2.legend()

plt.tight_layout()
plt.show()