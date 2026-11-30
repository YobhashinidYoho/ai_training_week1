#!/usr/bin/env python
# coding: utf-8

# In[1]:


#List Comprehension vs For Loop

##Aim Compare the speed of a for loop and a list comprehension using %timeit


# In[2]:


numbers = list(range(1000))

#for loop
def square_with_loop():
    result = []
    for n in numbers:
        result.append(n * n)
    return result

#list comprehension
def square_with_comprehension():
    return [n * n for n in numbers]


# ## For loop time

# In[3]:


get_ipython().run_line_magic('timeit', 'square_with_loop()')


# ## List comprehension time

# In[4]:


get_ipython().run_line_magic('timeit', 'square_with_comprehension()')


# ## Result

# ## Notebook vs .py file
# 1. Use a notebook to try ideas and see the output right away.
# 2. Use a notebook to show code, notes and results together to other people.
# 3. Use a .py file for a final program that runs from start to end.
# 4. Use a .py file when the code is reused by other files or tracked in Git.
