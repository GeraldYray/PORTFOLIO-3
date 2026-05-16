#!/usr/bin/env python
# coding: utf-8

# GERALD A. YRAY  BS CHEMICAL ENGINEERING 1A

# # STUDENT BURNOUT RISK CHECKER
# 
# This program evaluates a my burnout risk based on study hours, sleep hours, break time, and screen time.

# This project was inspired by my previous productivity tracker portfolio.
# I realized that productivity is not only about completing tasks, but also about maintaining balance and avoiding burnout.
# Because of that, I decided to improve the idea by creating a simple burnout risk checker using functions.

# In[18]:


# FUNCTION:  I used compute_productive_time to compute the total productive hours.

def compute_productive_time(study_hours, break_time):

    productive_time = study_hours + break_time

    return productive_time


# FUNCTION: I used compute_health_score to compute health score based on sleep hours.

def compute_health_score(sleep_hours):

    health_score = (sleep_hours / 8) * 100

    return health_score

# setting 8 hours as the optimal sleep hour


# FUNCTION: I used compute_burnout_score to compute the burnout score.

def compute_burnout_score(productive_time,screen_time,health_score):
    burnout_score = ( productive_time + screen_time - (health_score / 10) )

    return burnout_score


# In[19]:


# FUNCTION: I used display_burnout_result to display the burnout evaluation.
# This is a void function because it only prints output.

def display_burnout_result(burnout_score):

    if burnout_score <= 5:

        print("Healthy routine detected, nice ka boi.")

    elif burnout_score <= 10:

        print("Slight burnout risk.")

    elif burnout_score <= 15:

        print("High burnout risk detected.")

    else:

        print("Critical burnout level.")
        print("Take proper rest and kalma.")  


# # MAIN PROGRAM

# In[20]:


# INPUT SECTION


try:

# Measures total study time.
study_hours = float(input("Enter study hours: "))

# Measures total sleep time.
sleep_hours = float(input("Enter sleep hours: "))

# Measures break or relaxation time.
break_time = float(input("Enter break time hours: "))

# Measures entertainment screen time.
screen_time = float(input("Enter screen time hours: "))



#FUNCTION CALLS

productive_time = compute_productive_time(study_hours,  break_time)

health_score = compute_health_score(sleep_hours)

burnout_score = compute_burnout_score(productive_time, screen_time, health_score)


# OUTPUT SECTION

print("========== BURNOUT REPORT ==========")

print("Productive Time:", productive_time)

print("Health Score:", health_score)

print("Burnout Score:", burnout_score)


# FUNCTION CALL

display_burnout_result(burnout_score)

except:
print("Invalid input. Please enter numbers only.")


# In[ ]:




