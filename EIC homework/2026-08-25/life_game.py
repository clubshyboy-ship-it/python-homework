import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
N = 100
g = np.random.choice([0,1], N*N, p=[0.85,0.15]).reshape(N,N)
fig, ax = plt.subplots(); im = ax.imshow(g, cmap='binary')
def update(f):
    global g
    n = np.roll(g,1,0)+np.roll(g,-1,0)+np.roll(g,1,1)+np.roll(g,-1,1)+np.roll(np.roll(g,1,0),1,1)+np.roll(np.roll(g,1,0),-1,1)+np.roll(np.roll(g,-1,0),1,1)+np.roll(np.roll(g,-1,0),-1,1)
    g = (n==3) | (g & (n==2))
    im.set_array(g)
FuncAnimation(fig, update, interval=50)
plt.show()