import numpy as np
import matplotlib.pyplot as plt

aggragate_shots_made = []

for i in range(10000):
    shots_made = []
    for j in range(100):
        r = np.random.random()
        if r < 0.7:
            shots_made.append(1)
        else:
            shots_made.append(0)
    if sum(shots_made) >= 70:
        aggragate_shots_made.append(sum(shots_made))
    else:
        aggragate_shots_made.append(0)

print(np.mean(aggragate_shots_made))