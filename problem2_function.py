#!/usr/bin/env python
# coding: utf-8

# In[1]:


def compute_sorori_shinzaemon(n_days=100):
    """
    Here, we calculate the grains of rice received each day and the cumulative total
    According to the Sorori Shinzaemon doubling story.

    Parameters
    ----------
    n_days : int
        Number of days to receive rice (must be >= 1)

    Returns
    -------
    list_n_grains: list of int
        Number of grains received each day (length = n_days)
    list_total_grains: list of int
        Total number of grains received by each day (length = n_days)
    """
    # --- input validation ---
    if not isinstance(n_days, int) or n_days < 1:
        raise ValueError("n_days must be a positive integer")

    list_n_grains = []
    list_total_grains = []

    total = 0
    for day in range(1, n_days + 1):
        grains_today = 2 ** (day - 1)  # 1,2,4,8,16...
        total += grains_today

        list_n_grains.append(grains_today)
        list_total_grains.append(total)

    return list_n_grains, list_total_grains


# In[2]:


import matplotlib.pyplot as plt

# Create lists for days and grains
days = list(range(1, 101))
grains = [2 ** (day - 1) for day in days]

# Plot
plt.figure(figsize=(10, 6))
plt.plot(days, grains, marker='o', linestyle='-')
plt.title('Grains on Each Day (Exponential Growth)')
plt.xlabel('Day')
plt.ylabel('Number of Grains')
plt.yscale('log')  # Use log scale so we can see the curve better
plt.grid(True)
plt.show()


# ->> This grows very fast. For example:
# 
#     -> Day 1 → 1 grain
#     
#     -> Day 10 → 512 grains
#     
#     -> Day 100 → over 6×10^29
# 
# ->> If we plotted this on a normal (linear) y-axis, the curve would shoot upwards, and you’d barely see the early days.
# 
# ->> On a logarithmic y-axis, the plot compresses large values and spreads out small values, so an exponential function becomes a straight line.

# In[3]:


import matplotlib.pyplot as plt

# Days 1 to 100
days = list(range(1, 101))
grains = [2**(day - 1) for day in days]

plt.figure(figsize=(10, 6))
plt.plot(days, grains, marker='o', linestyle='-')

plt.title("Grains on Each Day (Linear Scale)")
plt.xlabel("Day")
plt.ylabel("Grains on the day")
plt.grid(True)

plt.show()


# ### Expected result
# 
#     -> The first few points will be almost flat near zero.
#     
#     -> Then the curve will shoot upwards very steeply toward the end.
#     
#     -> This is the classic exponential growth curve.

# In[4]:


cumulative = []
total = 0
for g in grains:
    total += g
    cumulative.append(total)

plt.figure(figsize=(10, 6))
plt.plot(days, cumulative, marker='o', linestyle='-', color='orange')

plt.title("Cumulative Grains by Day (Linear Scale)")
plt.xlabel("Day")
plt.ylabel("Total grains by that day")
plt.grid(True)

plt.show()


# In[5]:


import matplotlib.pyplot as plt

# we assume `days`, `grains`, and `cumulative` already exist from previous cells
plt.figure(figsize=(10, 6))

plt.plot(days, grains, marker='o', linestyle='-', label='Grains per Day')
plt.plot(days, cumulative, marker='o', linestyle='-', label='Cumulative Grains')

plt.title('Daily vs Cumulative Grains (Linear Scale)')
plt.xlabel('Day')
plt.ylabel('Number of Grains')
plt.legend()
plt.grid(True)

plt.show()


# In[6]:


def rice_growth(n):
    grains = []
    cumulative = []
    total = 0

    for day in range(1, n+1):
        # grains on this day (2^(day-1))
        g = 2 ** (day - 1)
        grains.append(g)

        # update cumulative total
        total += g
        cumulative.append(total)

    return grains, cumulative


# In[9]:


# Call the function for 100 days
grains, cumulative = rice_growth(100)

# Print the last values
print("Grains on day 100:", grains[-1])
print("Total grains by day 100:", cumulative[-1])


# In[10]:


import matplotlib.pyplot as plt

days = list(range(1, 101))  # days 1 to 100

plt.figure(figsize=(10, 6))
plt.plot(days, grains, label='Grains on that day')
plt.plot(days, cumulative, label='Cumulative grains')
plt.xlabel('Day')
plt.ylabel('Number of Grains')
plt.title('Rice Doubling Over 100 Days')
plt.legend()
plt.grid(True)
plt.show()


# In[ ]:




