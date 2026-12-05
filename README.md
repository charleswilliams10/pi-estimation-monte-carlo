# pi-estimation-monte-carlo
Using the Monte Carlo method to estimate pi by generating random points in a 2x2 square with an inscribed circle of radius 1. 

The area of the square is 4, and the area of the circle is just pi ($A=\pi r^2$). The ratio between the area of the circle and the area of the square is $\frac{\pi}{4}$.

It is possible to estimate the areas of both the circle and the whole square by generating random points within the shape (essentially throwing darts at a square board with a circle in it). The total amount of points (darts) is approximately the area of the square (4), while the total amount of points within the circle itself is approximately the area of the circle (pi). Thus the ratio of the areas of the square and circle are:

$$
\frac{\pi}{4} ≈ \frac{\text{points within the circle}}{\text{total number of points}}
$$

Therefore, rearranging for pi:

$$
\pi ≈ 4(\frac{\text{points within the circle}}{\text{total number of points}})
$$

These are examples of estimations of pi with increasing amounts of random points generated:

<img width="1207" height="321" alt="Screenshot 2026-12-05 at 20 14 16" src="https://github.com/user-attachments/assets/0654f2b0-a074-4549-95d8-6c4df926a30c" />

Created using Python (NumPy and Matplotlib)
