{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "15a10878-f1b0-4cf3-9b49-f7335359a17f",
   "metadata": {},
   "outputs": [],
   "source": [
    "import streamlit as st\n",
    "import pandas as pd\n",
    "import numpy as np\n",
    "\n",
    "# Load dataset\n",
    "df = pd.read_csv(\"airline_reviews.csv\")\n",
    "df[\"Recommended\"] = (df[\"Overall Rating\"] >= 7).astype(int)\n",
    "\n",
    "st.title(\"✈ Airline Review Recommendation System\")\n",
    "\n",
    "st.subheader(\"Dataset Preview\")\n",
    "st.dataframe(df.head())\n",
    "\n",
    "# ---------------------------\n",
    "# Rule-based recommender\n",
    "# ---------------------------\n",
    "def recommend_airlines(route=None, travel_class=None, traveller_type=None, top_n=5):\n",
    "    subset = df.copy()\n",
    "\n",
    "    if route:\n",
    "        subset = subset[subset[\"Route\"].str.contains(route, case=False, na=False)]\n",
    "    if travel_class:\n",
    "        subset = subset[subset[\"Class\"].str.contains(travel_class, case=False, na=False)]\n",
    "    if traveller_type:\n",
    "        subset = subset[subset[\"Type of Traveller\"].str.contains(traveller_type, case=False, na=False)]\n",
    "\n",
    "    if subset.empty:\n",
    "        return pd.DataFrame({\"Message\": [\"⚠️ No matching reviews found. Try broader filters.\"]})\n",
    "\n",
    "    summary = subset.groupby(\"Airline\").agg(\n",
    "        Avg_Rating=(\"Overall Rating\", \"mean\"),\n",
    "        Recommend_Rate=(\"Recommended\", \"mean\"),\n",
    "        Review_Count=(\"Airline\", \"count\")\n",
    "    ).reset_index()\n",
    "\n",
    "    summary[\"Weighted_Score\"] = (summary[\"Avg_Rating\"] * summary[\"Recommend_Rate\"]) * np.log1p(summary[\"Review_Count\"])\n",
    "\n",
    "    return summary.sort_values(by=[\"Weighted_Score\", \"Review_Count\"], ascending=[False, False]).head(top_n)\n",
    "\n",
    "# ---------------------------\n",
    "# Streamlit UI\n",
    "# ---------------------------\n",
    "st.subheader(\"🔍 Find Best Airlines\")\n",
    "\n",
    "route = st.text_input(\"Enter Route (optional, e.g. 'Singapore to London')\")\n",
    "travel_class = st.selectbox(\"Select Class\", [\"\", \"Economy Class\", \"Business Class\", \"First Class\"])\n",
    "traveller_type = st.selectbox(\"Traveller Type\", [\"\", \"Solo Leisure\", \"Business\", \"Couple Leisure\", \"Family Leisure\"])\n",
    "top_n = st.slider(\"Number of Recommendations\", 1, 10, 5)\n",
    "\n",
    "if st.button(\"Recommend\"):\n",
    "    results = recommend_airlines(route, travel_class, traveller_type, top_n)\n",
    "    st.dataframe(results)\n"
   ]
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python [conda env:base] *",
   "language": "python",
   "name": "conda-base-py"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.13.5"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
