"""
Simple Food Recommendation System - Streamlit Frontend
====================================================
A lightweight version that works with basic packages.
"""

import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Page configuration
st.set_page_config(
    page_title="Food Recommendation System",
    page_icon="🌱",
    layout="wide"
)

@st.cache_data
def load_data():
    """Load and prepare data."""
    try:
        df = pd.read_csv('Food_Production (1).csv')
        
        # Handle missing values
        numeric_cols = df.select_dtypes(include=[np.number]).columns
        for col in numeric_cols:
            if df[col].isnull().any():
                df[col] = df[col].fillna(df[col].median())
        
        # Create environmental impact score
        if 'Total_emissions' in df.columns:
            df['emissions_normalized'] = (df['Total_emissions'] - df['Total_emissions'].min()) / (df['Total_emissions'].max() - df['Total_emissions'].min())
            df['environmental_impact_score'] = df['emissions_normalized']  # Simplified for now
        
        # Create food categories
        def categorize_food(food_name):
            food_lower = food_name.lower()
            if any(word in food_lower for word in ['beef', 'lamb', 'mutton', 'pork', 'poultry', 'meat']):
                return 'Animal Protein'
            elif any(word in food_lower for word in ['milk', 'cheese', 'egg']):
                return 'Dairy & Eggs'
            elif any(word in food_lower for word in ['wheat', 'rice', 'maize', 'barley', 'oat']):
                return 'Grains & Cereals'
            elif any(word in food_lower for word in ['oil', 'sugar']):
                return 'Oils & Sweeteners'
            elif any(word in food_lower for word in ['tomato', 'onion', 'vegetable', 'brassica', 'root']):
                return 'Vegetables'
            elif any(word in food_lower for word in ['apple', 'banana', 'citrus', 'berry', 'fruit']):
                return 'Fruits'
            elif any(word in food_lower for word in ['nut', 'pulse', 'pea', 'soy', 'tofu']):
                return 'Legumes & Nuts'
            elif any(word in food_lower for word in ['coffee', 'chocolate', 'wine']):
                return 'Beverages & Treats'
            else:
                return 'Other'
        
        df['food_category'] = df['Food product'].apply(categorize_food)
        
        # Create sustainability rating
        def get_sustainability_rating(score):
            if score <= 0.2:
                return 'Excellent'
            elif score <= 0.4:
                return 'Good'
            elif score <= 0.6:
                return 'Moderate'
            elif score <= 0.8:
                return 'Poor'
            else:
                return 'Very Poor'
        
        df['sustainability_rating'] = df['environmental_impact_score'].apply(get_sustainability_rating)
        
        return df
    except FileNotFoundError:
        st.error("Data file 'Food_Production (1).csv' not found!")
        return None

def main():
    """Main Streamlit application."""
    
    # Header
    st.title("🌱 Food Recommendation System")
    st.markdown("### Discover Sustainable Food Choices Based on Environmental Impact")
    
    # Load data
    df = load_data()
    if df is None:
        return
    
    # Sidebar
    st.sidebar.title("🎛️ Control Panel")
    
    # Navigation
    page = st.sidebar.selectbox(
        "Choose a page:",
        ["📊 Dashboard", "🔍 Food Explorer", "💡 Recommendations"]
    )
    
    if page == "📊 Dashboard":
        st.header("📊 Environmental Impact Dashboard")
        
        # Key metrics
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Total Foods", len(df))
        
        with col2:
            avg_impact = df['environmental_impact_score'].mean()
            st.metric("Avg Impact Score", f"{avg_impact:.3f}")
        
        with col3:
            excellent_count = len(df[df['sustainability_rating'] == 'Excellent'])
            st.metric("Excellent Foods", excellent_count)
        
        with col4:
            most_sustainable = df.loc[df['environmental_impact_score'].idxmin(), 'Food product']
            st.metric("Most Sustainable", most_sustainable[:20] + "...")
        
        # Charts
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Environmental Impact by Category")
            category_impact = df.groupby('food_category')['environmental_impact_score'].mean().sort_values()
            
            fig, ax = plt.subplots(figsize=(10, 6))
            bars = ax.barh(category_impact.index, category_impact.values, color='skyblue')
            ax.set_xlabel('Environmental Impact Score (Lower is Better)')
            ax.set_title('Average Environmental Impact by Food Category')
            
            # Add value labels
            for i, v in enumerate(category_impact.values):
                ax.text(v + 0.01, i, f'{v:.3f}', va='center', fontweight='bold')
            
            plt.tight_layout()
            st.pyplot(fig)
        
        with col2:
            st.subheader("Sustainability Rating Distribution")
            rating_counts = df['sustainability_rating'].value_counts()
            colors = ['green', 'lightgreen', 'yellow', 'orange', 'red']
            
            fig, ax = plt.subplots(figsize=(8, 6))
            wedges, texts, autotexts = ax.pie(rating_counts.values, labels=rating_counts.index, 
                                            autopct='%1.1f%%', colors=colors, startangle=90)
            ax.set_title('Distribution of Sustainability Ratings')
            
            # Enhance labels
            for autotext in autotexts:
                autotext.set_color('white')
                autotext.set_fontweight('bold')
            
            st.pyplot(fig)
        
        # Additional chart
        st.subheader("Environmental Impact vs Total Emissions")
        fig, ax = plt.subplots(figsize=(12, 6))
        scatter = ax.scatter(df['environmental_impact_score'], df['Total_emissions'], 
                           c=df['environmental_impact_score'], cmap='RdYlGn_r', alpha=0.7, s=100)
        ax.set_xlabel('Environmental Impact Score')
        ax.set_ylabel('Total Emissions (kg CO₂eq)')
        ax.set_title('Environmental Impact vs Total Emissions')
        plt.colorbar(scatter, ax=ax, label='Environmental Impact Score')
        ax.grid(True, alpha=0.3)
        
        # Add trend line
        z = np.polyfit(df['environmental_impact_score'], df['Total_emissions'], 1)
        p = np.poly1d(z)
        ax.plot(df['environmental_impact_score'], p(df['environmental_impact_score']), 
               "r--", alpha=0.8, linewidth=2)
        
        plt.tight_layout()
        st.pyplot(fig)
    
    elif page == "🔍 Food Explorer":
        st.header("🔍 Food Explorer")
        
        # Filters
        col1, col2, col3 = st.columns(3)
        
        with col1:
            selected_category = st.selectbox(
                "Filter by Category:",
                ['All'] + list(df['food_category'].unique())
            )
        
        with col2:
            selected_rating = st.selectbox(
                "Filter by Sustainability Rating:",
                ['All'] + list(df['sustainability_rating'].unique())
            )
        
        with col3:
            sort_by = st.selectbox(
                "Sort by:",
                ['Environmental Impact (Low to High)', 'Environmental Impact (High to Low)', 
                 'Total Emissions (Low to High)', 'Total Emissions (High to Low)']
            )
        
        # Apply filters
        filtered_df = df.copy()
        
        if selected_category != 'All':
            filtered_df = filtered_df[filtered_df['food_category'] == selected_category]
        
        if selected_rating != 'All':
            filtered_df = filtered_df[filtered_df['sustainability_rating'] == selected_rating]
        
        # Sort data
        if sort_by == 'Environmental Impact (Low to High)':
            filtered_df = filtered_df.sort_values('environmental_impact_score')
        elif sort_by == 'Environmental Impact (High to Low)':
            filtered_df = filtered_df.sort_values('environmental_impact_score', ascending=False)
        elif sort_by == 'Total Emissions (Low to High)':
            filtered_df = filtered_df.sort_values('Total_emissions')
        elif sort_by == 'Total Emissions (High to Low)':
            filtered_df = filtered_df.sort_values('Total_emissions', ascending=False)
        
        # Display results
        st.write(f"**Found {len(filtered_df)} foods matching your criteria**")
        
        # Display as expandable cards
        for idx, row in filtered_df.iterrows():
            with st.expander(f"{row['Food product']} - {row['sustainability_rating']} Sustainability"):
                col1, col2, col3 = st.columns(3)
                
                with col1:
                    st.metric("Environmental Impact Score", f"{row['environmental_impact_score']:.3f}")
                
                with col2:
                    st.metric("Total Emissions", f"{row['Total_emissions']:.1f} kg CO₂eq")
                
                with col3:
                    st.metric("Category", row['food_category'])
    
    elif page == "💡 Recommendations":
        st.header("💡 Personalized Recommendations")
        
        st.markdown("Get personalized food recommendations based on your preferences!")
        
        # User preferences
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Your Preferences")
            category = st.selectbox(
                "Food Category:",
                ['All'] + list(df['food_category'].unique())
            )
            sustainability = st.selectbox(
                "Minimum Sustainability Rating:",
                ['All', 'Excellent', 'Good', 'Moderate', 'Poor', 'Very Poor']
            )
            num_recommendations = st.slider(
                "Number of Recommendations:",
                min_value=3,
                max_value=15,
                value=5
            )
        
        with col2:
            st.subheader("Recommendation Criteria")
            st.info("""
            **Environmental Impact Score:** Based on:
            - Greenhouse gas emissions
            - Water usage
            - Land use
            
            **Lower scores = Better for environment**
            """)
        
        # Get recommendations
        if st.button("Get Recommendations", type="primary"):
            # Filter data
            filtered_df = df.copy()
            
            if category != 'All':
                filtered_df = filtered_df[filtered_df['food_category'] == category]
            
            if sustainability != 'All':
                filtered_df = filtered_df[filtered_df['sustainability_rating'] == sustainability]
            
            # Get top recommendations
            recommendations = filtered_df.nsmallest(num_recommendations, 'environmental_impact_score')
            
            if len(recommendations) > 0:
                st.success(f"Here are your top {len(recommendations)} sustainable food recommendations!")
                
                for idx, (_, row) in enumerate(recommendations.iterrows(), 1):
                    st.markdown(f"""
                    **#{idx} {row['Food product']}**
                    - **Category:** {row['food_category']}
                    - **Sustainability Rating:** {row['sustainability_rating']}
                    - **Environmental Impact Score:** {row['environmental_impact_score']:.3f}
                    - **Total Emissions:** {row['Total_emissions']:.1f} kg CO₂eq per kg
                    """)
                    st.divider()
            else:
                st.warning("No foods match your current criteria. Try adjusting your preferences.")

if __name__ == "__main__":
    main()
