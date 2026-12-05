#Estimating Pi with Monte-Carlo

#A square of side length 2 is used, with a circle inscribed within it, with radius 1 (obviously)
#Area of square = 4, Area of circle = pi
#pi/4 ≈ (points within circle)/(total points)
#Multiply both sides by 4 to get an appriximation of pi

import numpy as np
import matplotlib.pyplot as plt

class Circle:
    def __init__(self, totalPoints):
        self.totalPoints = totalPoints

    def randomPoints(self, totalPoints):
        randX = np.random.uniform(-1, 1, size=totalPoints)
        randY = np.random.uniform(-1, 1, size=totalPoints)
        return randX, randY

fig, (ax1, ax2, ax3, ax4) = plt.subplots(1,4)

#Generating random x and y coordinates using a uniform distribution

plot1 = Circle(100)
plot2 = Circle(1000)
plot3 = Circle(10000)
plot4 = Circle(100000)

plots = [plot1, plot2, plot3, plot4]
axes = [ax1, ax2, ax3, ax4]

for plot, ax in zip(plots, axes):
    x, y = plot.randomPoints(plot.totalPoints)

    #To be within the circle, each point must have coordinates (x,y) such that x^2 + y^2 ≤ 1

    withinCircle = x**2 + y**2 <= 1   #Will return either 1 (true) or 0 (false)
    totalwithinCircle = np.sum(withinCircle)

    #Calculating approximation for pi (using method explained above)

    pi = 4*(totalwithinCircle/plot.totalPoints)
    print(pi)

    #For plotting points on the square graph straight away with origin in the centre 

    ax.set_aspect("equal")
    ax.set_xlim(-1, 1)
    ax.set_ylim(-1, 1)
    ax.scatter(x[withinCircle], y[withinCircle], c="red", s=5)
    ax.scatter(x[~withinCircle], y[~withinCircle], c="blue", s=5)
    ax.set_title(f"Pi = {pi} ({plot.totalPoints} points)")

fig.suptitle("Estimating Pi With Increasing Amounts of Points")
plt.show()
