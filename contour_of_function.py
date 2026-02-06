import matplotlib.pyplot as plt
import numpy as np
#Contour plot of a function
def f(x, y):
    return 3*x**2 + 4*y**2 + 6* (x**2) * y + 5*x *  y**2 + 5

x = np.linspace(-10000, 10000, 1000)
y = np.linspace(-10000, 10000, 1000)
X, Y = np.meshgrid(x, y)
Z = f(X, Y)

# Display the "counters"
plt.contour(X, Y, Z, levels=20)
plt.savefig('contour_plot.png')
plt.show()
