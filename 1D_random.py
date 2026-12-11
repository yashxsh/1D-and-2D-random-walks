import numpy as np 
import matplotlib.pyplot as plt

n=10000000
particles = np.zeros(n)
steps = 10000
for _ in range(steps):
    step = np.random.randint(-1,2,size=(n,))
    particles+=step 

dist, count = np.unique(particles,return_counts=True)
plt.plot(dist,count/n)
plt.xlabel("final position")
plt.ylabel("probability density")
plt.show()

