"""

Example Script - Trajectory Visualization

Runs a small simulation on SOL 16H toy data and saves
a plot comparing simulated price trajectories against
the actual historical tail.

"""


import numpy as np
import SpinMarket as TP
import matplotlib.pyplot as plt

def get_trajs(k, Phisto, N, Ns, alpha, p, start, sim_N, days_frac, rng):
    """
    Obtain sim_N number of trajectories from the time dependent simulation

    starting from our desired place. If start is set to 1 we start at the end

    of the price history and for example if start = 5/4 we start from 8 days in

    from the history. Then days_frac is the total time we would like to continue

    the sim. For example 1/10 gives an extra day of sim over history

    Parameters
    ----------
    k : The graph connectivities
    Phisto : Price history
    N : Size of the graph
    Ns : The sim price range size
    alpha : Distance scaling for price states
    p : Fraction of spins for each time step
    start : The fraction of historical prices we wish to start
    sim_N : Number of sims we would like to run
    days_frac : Fraction of days we would like to sim forward
    rng : The percent range of prices we would like to move up/down

    Returns
    -------
    trajs_main : sim_N number of trajectories to have stats data
    """
    trajs_main = []
    
    Phisto3 = np.copy(Phisto[0:int(len(Phisto)/(start))])
    
    G = TP.gen_graph(N, k, Phisto)
    
    time = int(len(Phisto)*days_frac)
    
    for i in range(sim_N):
        
        
        for j in range(time):
            
            Phisto3 = TP.single_transition(p,Phisto3,G,alpha,Ns,rng)
        trajs_main.append(Phisto3[int(len(Phisto)/(start))-1:])
        
        Phisto3 = np.copy(Phisto[0:int(len(Phisto)/(start))])
        
    return trajs_main


# Path is relative to the project root — run this script from there (e.g. `python Example.py`)
Phisto2 = np.copy(np.load("Toy Data/SOL250H.npy"))

# Simulation parameters
N = 2000
k = [0.1, 0.2, 0.5, 1]
Ns = 20
alpha = 3.5
p = 0.05
start = 10/8
sim_N = 5
days_frac = 2/10
rng = 0.02

len1 = int(len(Phisto2) * days_frac) + 1



test1 = get_trajs(k, Phisto2, N, Ns, alpha, p, start, sim_N, days_frac, rng)

# Plot
fig, ax = plt.subplots(figsize=(10, 5))

x = np.arange(0, len1)
ax.plot(x, Phisto2[int(len(Phisto2) / start) - 1:], "k", linewidth=1.5, label="Actual")

for i in range(len(test1)):
    label = f"Sim Traj {i + 1}"
    ax.plot(x, test1[i], alpha=0.6, linewidth=0.9, label=label)

ax.set_xlabel("Time Step")
ax.set_ylabel("Price")
ax.set_title("SOL 250H - Simulated vs Actual Trajectories")
ax.legend()
ax.grid(True, alpha=0.3)

fig.tight_layout()
fig.savefig("example_trajectories.jpg", dpi=200)
plt.close(fig)

print("Saved example_trajectories.jpg")
