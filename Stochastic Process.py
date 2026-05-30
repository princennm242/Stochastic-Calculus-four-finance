import numpy as np
import math
import matplotlib.pyplot as plt

class StochasticProcess :

    def time_step(self) :
        dW = np.random.normal(0, math.sqrt(self.delta_t))
        dS = self.drift * self.current_asset_price * self.delta_t + self.volatility * self.current_asset_price * dW
        self.asset_price.append(self.current_asset_price + dS)
        self.current_asset_price += dS

    def __init__(self, drift, volatility, delta_t, initial_asset_price) :
        self.drift = drift
        self.volatility = volatility
        self.delta_t = delta_t
        self.current_asset_price = initial_asset_price
        self.asset_price = [initial_asset_price]

processes = []

for i in range(100) :
    processes.append(StochasticProcess(0.05, 0.2, 1/365, 100))

tte = 1 #time to expiry in years
for process in processes :
    while (tte - process.delta_t) > 0 :
        process.time_step()
        tte -= process.delta_t

print(processes[0].asset_price)

x = plt.plot(np.arange(0, len(processes[0].asset_price)), processes[0].asset_price)

plt.show()
