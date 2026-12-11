import numpy as np 
import matplotlib.pyplot as plt 
import plotly.graph_objects as go
n = 1000000
particles = np.zeros(shape=(n,2))
steps = 10000

for _ in range(steps):
    step = np.random.randint(-1,2,size=(n,2))
    particles+=step 

dist = np.sqrt(particles[:,0]**2 + particles[:,1]**2)
count, edges = np.histogram(dist, bins=100, density=True)
plt.plot((edges[:-1] + edges[1:]) / 2, count)
plt.xlabel("radial distance")
plt.ylabel("probability density")
plt.show()

edges = np.arange(particles.min() - 0.5, particles.max() + 8.5, 8)
counts, xedges, yedges = np.histogram2d(particles[:, 0], particles[:, 1], bins=[edges, edges])

xc = (xedges[:-1] + xedges[1:]) / 2
yc = (yedges[:-1] + yedges[1:]) / 2

fig, ax = plt.subplots()
im = ax.pcolormesh(xc, yc, counts.T, cmap="hot", shading="nearest")
ax.set_aspect("equal")
fig.colorbar(im, label="Count")
plt.show()   

fig = go.Figure(data=go.Surface(x=xc, y=yc, z=counts.T, colorscale="Hot"))
fig.update_layout(title="3D Heatmap", width=800, height=600)
fig.show()
