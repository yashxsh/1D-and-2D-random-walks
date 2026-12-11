# 1D and 2D Random Walks

Simple Python scripts to simulate 1D and 2D discrete random walks with NumPy and plot the final particle distributions.

At each step, every particle moves independently by `-1`, `0`, or `+1` along each axis. After 10,000 steps, you can clearly see the Gaussian distribution show up in 1D and the circularly symmetric 2D spread (plus Rayleigh radial distribution) in 2D.

## Files

- `1D_random.py` — Simulates 10 million particles for 10,000 steps on a line and plots the probability density of their final positions.
- `2D_random.py` — Simulates 1 million particles for 10,000 steps on a 2D grid. Outputs three plots:
  - Radial distance distribution (Matplotlib)
  - 2D heatmap using `pcolormesh` (Matplotlib)
  - Interactive 3D surface plot (Plotly)
- `1D_random_fig.png` — Output plot from the 1D simulation.
- `2D_random_fig.png` — Radial distance distribution plot from the 2D simulation.
- `2D_random_heatmap.png` — 2D density heatmap from the 2D simulation.

## 1D Output

![1D Random Walk](1D_random_fig.png)

Since each single step is chosen uniformly from `{-1, 0, 1}`, the variance per step is $2/3$. Over $10,000$ steps, that gives a standard deviation of $\sigma = \sqrt{20000/3} \approx 81.65$ and a peak density around $0.0049$ at zero, which matches the plot nicely.

## 2D Output

![2D Random Walk](2D_random_fig.png)

![2D Random Walk Heatmap](2D_random_heatmap.png)

Because the $x$ and $y$ steps are independent, the final positions form a circularly symmetric 2D Gaussian with $\sigma \approx 81.65$ along each axis, while the radial distance $r = \sqrt{x^2 + y^2}$ follows a Rayleigh distribution peaking around $r = \sigma \approx 81.65$.
