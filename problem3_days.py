#!/usr/bin/env python
# coding: utf-8

# ### If:
# 
# ->> **total_grains:** is total rice grains
# 
# ->> **grains_per_person_per_day:** is how many grains one person eats each day
# 
# ->> **people:** is number of people

# ### Days formula
# 
# ![days = \frac{totalGrains}{grainsPerPersonPerDay \times people}](https://latex.codecogs.com/svg.latex?days%20%3D%20%5Cfrac%7BtotalGrains%7D%7BgrainsPerPersonPerDay%20%5Ctimes%20people%7D)
# 

# In[6]:


def compute_sorori_shinzaemon(n_days=180):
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


# In[7]:


def days_of_food(total_grains, people, grains_per_person_per_day=3500):
    """
    Calculate how many full days a given amount of rice can feed a number of people.

    Parameters
    ----------
    total_grains : int
        Total number of rice grains available.
    people: int
        The number of people who will be eating the rice.
    grains_per_person_per_day: int, optional
        Number of rice grains each person eats per day (default is 3500).
    
    -For the purpose of this project, I assumed that each person consumes 8 ounces of rice per day, which is approximately 3500  grains.
    -This estimation is based on general nutritional guidelines and typical serving sizes.

    Returns
    -------
    int
        The number of full days the rice will last for the given number of people.
    """
    total_daily_consumption = people * grains_per_person_per_day
    days = total_grains // total_daily_consumption  # use floor division to get whole days
    return days


# In[8]:


list_n_grains, list_total_grains = compute_sorori_shinzaemon(n_days=180)
total_grains = list_total_grains[-1]  # total grains after 180 days
people = 30

print("Grains on day 180:", list_n_grains[-1])
print("Total grains by day 180:", total_grains)
print("Days the rice can feed", people, "people:", days_of_food(total_grains, people))



# **👉 We use // (integer division) because we want whole days, not fractions of a day.**
# 
#     /: would give decimals — like 12072862859316470490444792.35238… days
#     
#     //: cuts off the decimal part and gives just the whole number of complete days the rice can last
