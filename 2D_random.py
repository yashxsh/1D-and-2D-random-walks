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
dist = np.round(dist,decimals=2)
value , count = np.unique(dist,return_counts=True)
plt.plot(value,count/n)
plt.xlabel("radial distance")
plt.ylabel("probability density")
plt.show()

counts, xedges, yedges = np.histogram2d(particles[:, 0], particles[:, 1], bins=1000)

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
