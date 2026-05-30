import numpy as np
import math
import matplotlib.pyplot as plt

class StochasticProcess :

    def time_step(self) :
        dW = np.random.normal(0, math.sqrt(self.delta_t))
        dS = self.drift * self.current_asset_price * self.delta_t + self.asset_volatility * self.current_asset_price * dW
        self.asset_prices.append(self.current_asset_price + dS)
        self.current_asset_price += dS

    def __init__(self, asset_price, drift, asset_volatility, delta_t) :
        self.asset_prices = []
        self.current_asset_price = asset_price
        self.asset_prices.append(asset_price)
        self.drift = drift
        self.asset_volatility = asset_volatility
        self.delta_t = delta_t

class call_option :


    def __init__(self, strike_price) :
        self.strike_price = strike_price


class EuroCallsimulation :

    def __init__(self, CallOption, n_options, initial_asset_price, drift, delta_t, volatility, time_to_expiry, risk_free_rate) :
        self.call_option = CallOption
        self.n_options = n_options
        self.initial_asset_price = initial_asset_price
        self.drift = drift
        self.delta_t = delta_t
        self.volatility = volatility
        self.time_to_expiry = time_to_expiry
        self.risk_free_rate = risk_free_rate

        stochastic_processes = []
        for i in range(n_options) :
            stochastic_processes.append(StochasticProcess(initial_asset_price, drift, volatility, delta_t))
        
        for stochastic_process in stochastic_processes :
            tte = time_to_expiry
            while (tte - stochastic_process.delta_t) > 0 :
                tte -= stochastic_process.delta_t
                stochastic_process.time_step()
        
        payoffs = []
        for stochastic_process in stochastic_processes :
            payoff = stochastic_process.asset_prices[- 1] - self.call_option.strike_price
            z = payoff if payoff > 0 else 0
            payoffs.append(z)
        self.option_price = np.exp(-risk_free_rate * time_to_expiry) * np.mean(payoffs)   

print(EuroCallsimulation(call_option(130), 1000, 295.48, 0, 1/365, 0.0625, 36/365, 0.08).option_price)