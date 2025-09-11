#!/usr/bin/env python
# coding: utf-8

# In[10]:

import matplotlib
matplotlib.use("Agg")   # non-GUI backend for headless environments


def compute_sorori_shinzaemon(n_days=100):
    """
    Returns;
    - list_n_grains: number of grains received on each day (day 1..n_days)
    - list_total_grains: cumulative total received by each day
    """
    list_n_grains = []
    list_total_grains = []
    total = 0

    for day in range(1, n_days + 1):

        grains_today = 2 ** (day - 1)   # grains on this day
        total += grains_today           # add today's grains to the running total

        list_n_grains.append(grains_today)
        list_total_grains.append(total)

    return list_n_grains, list_total_grains


# In[11]:


# Call the function for 100 days
list_n_grains, list_total_grains = compute_sorori_shinzaemon(100)

# Print grains on day 100 and cumulative total by day 100
print("Grains on day 100:", list_n_grains[-1])
print("Total grains by day 100:", list_total_grains[-1])


# In[12]:


import matplotlib.pyplot as plt
import os

# Ensure 'plots' folder exists
os.makedirs("plots", exist_ok=True)


days = list(range(1, 101))  # x-axis (1 to 100)

plt.figure(figsize=(10, 6))

# Daily grains
plt.plot(days, list_n_grains, label="Grains per Day")

# Cumulative total
plt.plot(days, list_total_grains, label="Total Grains (Cumulative)")

# We get a straight line with a positive gradient when we use a log scale
plt.xlabel("Day")
plt.ylabel("Number of Grains")
plt.title("Sorori Shinzaemon Rice Doubling - 100 Days")
plt.legend()
plt.yscale('log')  # use log scale to see trend because numbers will grow extremely HUGE
plt.grid(True)

plt.savefig("plots/problem1_log.png")   # change filename per problem file
plt.close()
# plt.show()


# In[13]:

# We get an exponential line with a sharp increase towards the end when we use a linear scale

plt.figure(figsize=(10, 6))

plt.plot(days, list_n_grains, label="Grains per Day")
plt.plot(days, list_total_grains, label="Total Grains (Cumulative)")

plt.xlabel("Day")
plt.ylabel("Number of Grains")
plt.title("Sorori Shinzaemon Rice Doubling - 100 Days (Linear Scale)")
plt.legend()
plt.grid(True)

plt.savefig("plots/problem1_expo.png")   # change filename per problem file
plt.close()
# plt.show()

