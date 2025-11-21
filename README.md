# 📈 Top Instagram Influencers Data (Cleaned) Dashboard

## Project Overview

This project simulates the role of a **Business Analyst** to analyze a dataset of top global Instagram influencers. The goal is to identify trends in engagement, growth potential, and geographical influence to inform digital marketing and partnership strategies.

- **Domain:** Business Analyst / Digital Marketing
- **Project Difficulty:** Intermediate
- **Tools Used:** Python (Pandas, NumPy, Matplotlib, Seaborn), SQL (Simulated via Pandas), Tableau (Dashboarding phase).

## 🎯 Objectives

1.  **Data Cleaning and Transformation:** Convert complex string data (e.g., '475.8m', '1.39%') into numerical formats for analysis.
2.  **Growth Potential Analysis:** Identify influencers experiencing recent growth (new post likes > 10% increase over historical average).
3.  **Geographical Influence:** Analyze the average influence score across different countries.
4.  **Follower vs. Engagement Trend:** Visualize the relationship between reach (Followers) and influence (Engagement Rate) to spot high-ROI micro-influencers.

## 💾 Dataset

The project uses the `top_insta_influencers_data.csv` file.

| Attribute | Description |
| :--- | :--- |
| **channel\_info** | Influencer's Instagram username. |
| **influence\_score** | Score based on mentions, importance, and popularity. |
| **followers** | Influencer's current follower count (Reach). |
| **avg\_likes** | Average likes per post historically. |
| **new\_post\_avg\_like** | Average likes on recent posts (Growth indicator). |
| **60\_day\_eng\_rate** | Engagement rate over the last 60 days. |

## 🔑 Key Findings & Analysis Highlights

The core script performs three key analyses:

1.  **High-Growth Influencers:** Identifies influencers whose recent content shows significantly higher engagement than their average, indicating upward trends.
2.  **Country Influence Ranking:** Provides a ranked list of countries based on the average influence score of their top-tier influencers.
3.  **Micro-Influencer Identification:** A scatter plot is generated (`followers_vs_engagement_scatter.png`) which plots Followers (Log Scale) against Engagement Rate. Influencers with high engagement rates despite having lower follower counts are prime targets for focused marketing efforts.

## 🚀 How to Run the Project

1.  **Clone the Repository (or setup the structure):**
    ```bash
    Instagram_Influencer_Analysis/
    ├── data/
    ├── src/
    └── output/
    ```

2.  **Setup Virtual Environment and Install Dependencies:**
    ```bash
    # Create and activate environment
    python -m venv insta-env
    .\insta-env\Scripts\activate
    
    # Install dependencies
    pip install -r requirements.txt
    ```

3.  **Place Data:** Ensure the `top_insta_influencers_data.csv` file is placed inside the `data/` directory.

4.  **Execute the Script:**
    ```bash
    python src/main.py
    ```

The script will print the growth and country analysis reports directly to the console and save the scatter plot visualization to the `output/` directory.