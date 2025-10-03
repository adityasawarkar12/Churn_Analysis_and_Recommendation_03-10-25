import pandas as pd
from sklearn.preprocessing import MinMaxScaler
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np


# Part B – Simple Recommendation Prototype

def recommend_offer(customer):
    if customer['data_usage'] > 50:
        return "Upgrade to Unlimited Data Plan"
    elif customer['tenure'] > 36 and customer['churn_prob'] > 0.5:
        return "Offer 10% loyalty discount"
    elif customer['data_usage'] < 10 and customer['call_minutes'] < 200:
        return "Switch to Basic Plan to save cost"
    else:
        return "Standard Plan - No change needed"

# Test cases
customers = [
    {'data_usage': 60, 'call_minutes': 300, 'tenure': 12, 'churn_prob': 0.2},
    {'data_usage': 15, 'call_minutes': 150, 'tenure': 40, 'churn_prob': 0.6},
    {'data_usage': 5, 'call_minutes': 100, 'tenure': 8, 'churn_prob': 0.1}
]

for i, cust in enumerate(customers, 1):
    offer = recommend_offer(cust)
    print(f"Customer {i} Recommendation: {offer}")
