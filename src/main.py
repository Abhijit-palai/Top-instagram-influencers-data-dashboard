import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# --- Configuration ---
FILE_NAME = "./data/top_insta_influencers_data.csv"
OUTPUT_DIR = "output/" # Assumes output/ exists or is created before running

try:
    df = pd.read_csv(FILE_NAME)
except FileNotFoundError:
    print(f"Error: {FILE_NAME} not found. Please check file path.")
    exit()

# --- 1. DATA CLEANING AND TRANSFORMATION ---

# Helper function to convert abbreviated numerical strings (k, m, b) to actual numerical values
def convert_abbreviated_number(value):
    if pd.isna(value):
        return None
    value = str(value).strip().lower()
    
    if 'b' in value:
        return float(value.replace('b', '')) * 1e9
    elif 'm' in value:
        return float(value.replace('m', '')) * 1e6
    elif 'k' in value:
        return float(value.replace('k', '')) * 1e3
    else:
        # Handle cases where value is already a numerical string
        try:
            return float(value)
        except ValueError:
            return None # Return None if conversion fails

# Apply conversion to relevant columns
cols_to_convert = ['posts', 'followers', 'avg_likes', 'new_post_avg_like', 'total_likes']
for col in cols_to_convert:
    df[col] = df[col].apply(convert_abbreviated_number)

# Clean and convert '60_day_eng_rate' to a float percentage (e.g., 1.39 for 1.39%)
# New column name reflects the clean data type
df['60_day_eng_rate_perc'] = df['60_day_eng_rate'].str.replace('%', '', regex=False).astype(float)
df.drop('60_day_eng_rate', axis=1, inplace=True) 

# Handle missing 'country' values by filling with 'Unknown'
df['country'].fillna('Unknown', inplace=True)

# Handle any remaining single missing value in the engagement rate by filling with the median
median_eng_rate = df['60_day_eng_rate_perc'].median()
df['60_day_eng_rate_perc'].fillna(median_eng_rate, inplace=True, ) # Suppress FutureWarning

print("Data Cleaning and Numerical Conversion Complete.")

# --- 2. BUSINESS ANALYSIS (SQL Simulation) ---

# A. Analysis 1: Growth Potential (New Post Like Analysis)
# Identify influencers whose new post average likes are > 10% greater than their average likes
growth_threshold = 1.1
growth_influencers = df[df['new_post_avg_like'] > df['avg_likes'] * growth_threshold]

growth_report = growth_influencers[['channel_info', 'avg_likes', 'new_post_avg_like']].sort_values(
    by='new_post_avg_like', ascending=False
).reset_index(drop=True)

# Format the money columns for better dashboard presentation (e.g., 5.4M)
def format_money(value):
    if value >= 1e9:
        return f'{value/1e9:.1f}B'
    elif value >= 1e6:
        return f'{value/1e6:.1f}M'
    return f'{value:,.0f}'

growth_report['avg_likes'] = growth_report['avg_likes'].apply(format_money)
growth_report['new_post_avg_like'] = growth_report['new_post_avg_like'].apply(format_money)

print("\n--- A. Growth Potential Influencers (10% recent like increase) ---")
print(growth_report.to_markdown(index=True, numalign="left", stralign="left"))


# B. Analysis 2: Country-wise Average Influence Score
# AVG(influence_score) GROUP BY country
country_influence = df.groupby('country')['influence_score'].mean().sort_values(ascending=False).to_frame(name='Avg_Influence_Score')
country_influence['Avg_Influence_Score'] = country_influence['Avg_Influence_Score'].round(2)

print("\n--- B. Country-wise Average Influence Score (Top 10) ---")
print(country_influence.head(10).to_markdown(numalign="left", stralign="left"))


# --- 3. BUSINESS ANALYSIS (VISUALIZATION) ---

# C. Analysis 3: Follower vs. Engagement Trend (Scatter Plot)
# Scatter plot of engagement rate vs followers to identify micro-influencers

plt.figure(figsize=(12, 7))

# Plotting the percentage (60_day_eng_rate_perc) against Followers
# Use log scale for Followers (x-axis) for better visualization of spread
sns.scatterplot(
    data=df, 
    x='followers', 
    y='60_day_eng_rate_perc', 
    hue='country', 
    palette='viridis', 
    s=50, 
    alpha=0.7
)

# Set x-axis to log scale for better visualization of spread
plt.xscale('log')
# Create a regression line to show the general trend (optional but informative)
sns.regplot(
    data=df, 
    x='followers', 
    y='60_day_eng_rate_perc', 
    scatter=False, 
    color='red', 
    line_kws={'linestyle': '--', 'linewidth': 1}
)


# Customize the axis labels and title
plt.title('Followers vs. 60-Day Engagement Rate (Micro-Influencer Identification)', fontsize=16)
plt.xlabel('Followers (Log Scale)', fontsize=12)
plt.ylabel('60-Day Engagement Rate (%)', fontsize=12)

# Adjust legend placement
plt.legend(title='Country', bbox_to_anchor=(1.05, 1), loc='upper left')

plt.tight_layout()
plt.savefig(OUTPUT_DIR + 'followers_vs_engagement_scatter.png')
plt.close()

print("\nC. Scatter plot (Followers vs. Engagement Rate) visualization saved to 'output/' directory.")

