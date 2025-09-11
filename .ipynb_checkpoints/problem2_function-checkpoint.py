
#!/usr/bin/env python
# coding: utf-8


import matplotlib
matplotlib.use("Agg")   # non-GUI backend for headless environments

import matplotlib.pyplot as plt
import os

# Ensure 'plots' folder exists
os.makedirs("plots", exist_ok=True)


def compute_sorori_shinzaemon(n_days=100):
    """
    Calculate daily and cumulative grains of rice according to the Sorori Shinzaemon story.

    Parameters
    ----------
    n_days : int
        Number of days to receive rice (>= 1)

    Returns
    -------
    days : list of int
        Day numbers from 1 to n_days
    daily_grains : list of int
        Number of grains received each day
    cumulative_grains : list of int
        Total grains by each day
    """
    if not isinstance(n_days, int) or n_days < 1:
        raise ValueError("n_days must be a positive integer")

    days = list(range(1, n_days + 1))
    daily_grains = []
    cumulative_grains = []

    total = 0
    for day in days:
        g = 2 ** (day - 1)      # grains today
        total += g              # update cumulative
        daily_grains.append(g)
        cumulative_grains.append(total)

    return days, daily_grains, cumulative_grains


# --- Use the function ---
days, grains, cumulative = compute_sorori_shinzaemon(100)

# 1. Daily grains (log scale)
plt.figure(figsize=(10, 6))
plt.plot(days, grains, marker='o', linestyle='-')
plt.title('Grains on Each Day (Log Scale)')
plt.xlabel('Day')
plt.ylabel('Grains')
plt.yscale('log')
plt.grid(True)
plt.savefig("plots/problem2_daily_grains_log.png")
plt.close()
# plt.show()

# 2. Daily grains (linear scale)
plt.figure(figsize=(10, 6))
plt.plot(days, grains, marker='o', linestyle='-')
plt.title("Grains on Each Day (Linear Scale)")
plt.xlabel("Day")
plt.ylabel("Grains")
plt.grid(True)
plt.savefig("plots/problem2_daily_grains_linear.png")
plt.close()
# plt.show()

# 3. Cumulative grains (linear scale)
plt.figure(figsize=(10, 6))
plt.plot(days, cumulative, marker='o', linestyle='-', color='orange')
plt.title("Cumulative Grains by Day (Linear Scale)")
plt.xlabel("Day")
plt.ylabel("Total Grains")
plt.grid(True)
plt.savefig("plots/problem2_cumulative_grains_linear.png")
plt.close()
# plt.show()

# 4. Daily vs Cumulative (combined plot)
plt.figure(figsize=(10, 6))
plt.plot(days, grains, marker='o', linestyle='-', label='Grains per Day')
plt.plot(days, cumulative, marker='o', linestyle='-', label='Cumulative Grains')
plt.title('Daily vs Cumulative Grains (Linear Scale)')
plt.xlabel('Day')
plt.ylabel('Number of Grains')
plt.legend()
plt.grid(True)
plt.savefig("plots/problem2_combined_grains_linear.png")
plt.close()
# plt.show()

# --- Print summary values ---
print("Grains on day 100:", grains[-1])
print("Total grains by day 100:", cumulative[-1])
