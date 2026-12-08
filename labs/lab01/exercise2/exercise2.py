# Lab 01 Exercise 2: Camping Logistics
import math

def calculate_tent_cost (participants, tent_capacity, tent_price) :
    tentneeded = math.ceil(participants/tent_capacity)
    return (tent_price * tentneeded)