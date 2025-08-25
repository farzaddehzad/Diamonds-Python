import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load the diamonds dataset
df = pd.read_csv("diamonds/diamonds.csv")

# Data preprocessing
df = df[(df.x != 0) | (df.y != 0) | (df.z != 0)]
df['price_per_carat'] = df['price'] / df['carat']

# Define categorical orders
cut_order = ['Fair', 'Good', 'Very Good', 'Premium', 'Ideal']
color_order = ['J', 'I', 'H', 'G', 'F', 'E', 'D']
clarity_order = ['I1', 'SI2', 'SI1', 'VS2', 'VS1', 'VVS2', 'VVS1', 'IF']

df['cut'] = pd.Categorical(df['cut'], cut_order, ordered=True)
df['color'] = pd.Categorical(df['color'], color_order, ordered=True)
df['clarity'] = pd.Categorical(df['clarity'], clarity_order, ordered=True)

# Streamlit application layout
st.title("Diamantanalys med Streamlit")

# Sidebar for user input
st.sidebar.header("Filter")
carat_range = st.sidebar.slider("Carat", min_value=0.0, max_value=5.0, value=(0.5, 2.5))
filtered_df = df[(df['carat'] >= carat_range[0]) & (df['carat'] <= carat_range[1])]

# Display data
st.subheader("Data Overview")
st.write(filtered_df)

# Correlation matrix
st.subheader("Korrelationsmatris")
corr = filtered_df[['price', 'carat', 'cut_ord', 'color_ord', 'clarity_ord', 'price_per_carat']].corr()
fig, ax = plt.subplots()
im = ax.imshow(corr.values)
ax.set_xticks(range(corr.shape[1]))
ax.set_yticks(range(corr.shape[1]))
ax.set_xticklabels(corr.columns, rotation=45, ha='right')
ax.set_yticklabels(corr.columns)
plt.title('Korrelationsmatris')
plt.colorbar(im)
plt.tight_layout()
st.pyplot(fig)

# Price vs Carat scatter plot
st.subheader("Carat vs Price")
plt.figure()
plt.scatter(filtered_df['carat'], filtered_df['price'], s=3)
plt.title('Carat vs Price (linjär approx.)')
plt.xlabel('Carat')
plt.ylabel('Price (USD)')
st.pyplot(plt)