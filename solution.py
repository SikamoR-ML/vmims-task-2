import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import gaussian_kde

x = np.array(input('Выборка: ').split(), float)
t = np.linspace(x.min() - x.std(), x.max() + x.std(), 500)
plt.plot(t, gaussian_kde(x)(t))
plt.show()
