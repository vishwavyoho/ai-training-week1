#!/usr/bin/env python
# coding: utf-8

# # Week 1 - Jupyter Practice
# This notebook is for practicing Python, %timeit and Jupyter basics

# In[2]:


get_ipython().run_line_magic('timeit', '[x**2 for x in range(10000)]')


# In[4]:


get_ipython().run_cell_magic('timeit', '', 'result = []\nfor x in range(10000):\n    result.append(x**2)\n')


# In[6]:


result = [x**2 for x in range(10000)]
print(result[:10])
print(len(result))


# ## Observation
# List comprehension is faster than for loop + append

# In[7]:


get_ipython().run_line_magic('timeit', 'sum([x**2 for x in range(10000)])')
get_ipython().run_line_magic('timeit', 'sum(x**2 for x in range(10000))')


# ## Notebook vs .py file
# 1. Use Notebook for exploring data, testing ideas quickly, and showing outputs with charts.
# 2. Use Notebook for learning and demo, because you can run cell by cell and see results.
# 3. Use .py file for final clean code, reusable functions, and production scripts.
# 4. Use .py file for automation and Git, because it is easy to review and run from terminal.
