"""
Food Recommendation System - Streamlit Frontend
==============================================
Interactive web application for exploring environmental impact of food production
and getting sustainable food recommendations.
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import warnings
warnings.filterwarnings('ignore')

# Page configuration
st.set_page_config(
    page_title="Food Recommendation System",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #2E8B57;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 5px solid #2E8B57;
    }
    .recommendation-card {
        background-color: #e8f5e8;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 0.5rem 0;
        border-left: 5px solid #4CAF50;
    }
    .warning-card {
        background-color: #fff3cd;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 0.5rem 0;
        border-left: 5px solid #ffc107;
    }
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_and_prepare_data():
    """Load and prepare data with caching for better performance."""
    try:
        df = pd.read_csv('Food_Production (1).csv')
        
        # Handle missing values
        numeric_cols = df.select_dtypes(include=[np.number]).columns
        for col in numeric_cols:
            if df[col].isnull().any():
                median_val = df[col].median()
                df[col] = df[col].fillna(median_val)
        
        # Create environmental impact score
        if 'Total_emissions' in df.columns:
            df['emissions_normalized'] = (df['Total_emissions'] - df['Total_emissions'].min()) / (df['Total_emissions'].max() - df['Total_emissions'].min())
            
            # Initialize other normalized features
            water_weight = 0.0
            land_weight = 0.0
            
            if 'Freshwater withdrawals per kilogram (liters per kilogram)' in df.columns:
                df['water_normalized'] = (df['Freshwater withdrawals per kilogram (liters per kilogram)'] - df['Freshwater withdrawals per kilogram (liters per kilogram)'].min()) / (df['Freshwater withdrawals per kilogram (liters per kilogram)'].max() - df['Freshwater withdrawals per kilogram (liters per kilogram)'].min())
                water_weight = 0.3
            else:
                df['water_normalized'] = 0.5
                water_weight = 0.0
                
            if 'Land use per kilogram (m² per kilogram)' in df.columns:
                df['land_normalized'] = (df['Land use per kilogram (m² per kilogram)'] - df['Land use per kilogram (m² per kilogram)'].min()) / (df['Land use per kilogram (m² per kilogram)'].max() - df['Land use per kilogram (m² per kilogram)'].min())
                land_weight = 0.3
            else:
                df['land_normalized'] = 0.5
                land_weight = 0.0
            
            # Adjust emissions weight based on available data
            emissions_weight = 1.0 - water_weight - land_weight
            
            # Create composite environmental impact score
            df['environmental_impact_score'] = (
                df['emissions_normalized'] * emissions_weight +
                df['water_normalized'] * water_weight +
                df['land_normalized'] * land_weight
            )
        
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
        st.error("Data file 'Food_Production (1).csv' not found. Please ensure the file is in the same directory as this app.")
        return None

def create_environmental_impact_chart(df):
    """Create environmental impact by category chart."""
    category_impact = df.groupby('food_category')['environmental_impact_score'].mean().sort_values()
    
    fig = px.bar(
        x=category_impact.values,
        y=category_impact.index,
        orientation='h',
        title='Average Environmental Impact by Food Category',
        labels={'x': 'Environmental Impact Score (Lower is Better)', 'y': 'Food Category'},
        color=category_impact.values,
        color_continuous_scale='RdYlGn_r'
    )
    
    fig.update_layout(
        height=500,
        showlegend=False,
        title_font_size=16
    )
    
    return fig

def create_sustainability_distribution(df):
    """Create sustainability rating distribution."""
    rating_counts = df['sustainability_rating'].value_counts()
    colors = ['#4CAF50', '#8BC34A', '#FFC107', '#FF9800', '#F44336']
    
    fig = px.pie(
        values=rating_counts.values,
        names=rating_counts.index,
        title='Distribution of Sustainability Ratings',
        color_discrete_sequence=colors
    )
    
    fig.update_traces(textposition='inside', textinfo='percent+label')
    fig.update_layout(height=400)
    
    return fig

def create_emissions_scatter(df):
    """Create emissions vs environmental impact scatter plot."""
    fig = px.scatter(
        df,
        x='environmental_impact_score',
        y='Total_emissions',
        color='food_category',
        size='environmental_impact_score',
        hover_data=['Food product', 'sustainability_rating'],
        title='Environmental Impact vs Total Emissions',
        labels={
            'environmental_impact_score': 'Environmental Impact Score',
            'Total_emissions': 'Total Emissions (kg CO₂eq)'
        }
    )
    
    fig.update_layout(height=500)
    return fig

def create_production_stages_chart(df):
    """Create production stages contribution chart."""
    production_stages = {
        'Land Use Change': 'Land use change',
        'Animal Feed': 'Animal Feed', 
        'Farm': 'Farm',
        'Processing': 'Processing',
        'Transport': 'Transport',
        'Packaging': 'Packging',
        'Retail': 'Retail'
    }
    
    stage_contributions = {}
    for stage_name, column_name in production_stages.items():
        if column_name in df.columns:
            stage_contributions[stage_name] = df[column_name].mean()
    
    values = list(stage_contributions.values())
    fig = px.bar(
        x=list(stage_contributions.keys()),
        y=values,
        title='Average Environmental Impact by Production Stage',
        labels={'x': 'Production Stage', 'y': ''},
        color=values,
        color_continuous_scale='Reds',
        text=values
    )
    
    fig.update_traces(
        texttemplate='%{text:.2f}',
        textposition='outside',
        cliponaxis=False
    )
    
    fig.update_layout(
        height=400,
        xaxis_tickangle=-45,
        yaxis_showticklabels=False,
        yaxis_title=None,
        yaxis_gridcolor='rgba(0,0,0,0)'
    )
    return fig

def get_recommendations(df, preferences):
    """Get personalized food recommendations based on user preferences."""
    filtered_df = df.copy()
    
    # Filter by category if specified
    if preferences['category'] != 'All':
        filtered_df = filtered_df[filtered_df['food_category'] == preferences['category']]
    
    # Filter by sustainability rating if specified
    if preferences['sustainability'] != 'All':
        filtered_df = filtered_df[filtered_df['sustainability_rating'] == preferences['sustainability']]
    
    # Sort by environmental impact score (lower is better)
    recommendations = filtered_df.nsmallest(preferences['num_recommendations'], 'environmental_impact_score')
    
    return recommendations

def main():
    """Main Streamlit application."""
    
    # Header
    st.markdown('<h1 class="main-header">🌱 Food Recommendation System</h1>', unsafe_allow_html=True)
    st.markdown("### Discover Sustainable Food Choices Based on Environmental Impact")
    
    # Load data
    df = load_and_prepare_data()
    if df is None:
        return
    
    # Sidebar
    st.sidebar.title("🎛️ Control Panel")
    
    # Navigation
    page = st.sidebar.selectbox(
        "Choose a page:",
        ["📊 Dashboard", "🔍 Food Explorer", "💡 Recommendations", "📈 Analysis", "ℹ️ About"]
    )
    
    if page == "📊 Dashboard":
        st.header("📊 Environmental Impact Dashboard")
        
        # Key metrics
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric(
                label="Total Foods Analyzed",
                value=len(df),
                delta=None
            )
        
        with col2:
            avg_impact = df['environmental_impact_score'].mean()
            st.metric(
                label="Average Environmental Impact",
                value=f"{avg_impact:.3f}",
                delta=None
            )
        
        with col3:
            excellent_count = len(df[df['sustainability_rating'] == 'Excellent'])
            st.metric(
                label="Excellent Sustainability",
                value=excellent_count,
                delta=f"{excellent_count/len(df)*100:.1f}%"
            )
        
        with col4:
            most_sustainable = df.loc[df['environmental_impact_score'].idxmin(), 'Food product']
            st.metric(
                label="Most Sustainable Food",
                value=most_sustainable,
                delta=None
            )
        
        # Charts
        col1, col2 = st.columns(2)
        
        with col1:
            st.plotly_chart(create_environmental_impact_chart(df), use_container_width=True)
        
        with col2:
            st.plotly_chart(create_sustainability_distribution(df), use_container_width=True)
        
        # Additional charts
        st.plotly_chart(create_emissions_scatter(df), use_container_width=True)
        
        col1, col2 = st.columns(2)
        with col1:
            st.plotly_chart(create_production_stages_chart(df), use_container_width=True)
    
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
        
        # Display as cards
        for idx, row in filtered_df.iterrows():
            with st.expander(f"{row['Food product']} - {row['sustainability_rating']} Sustainability"):
                col1, col2, col3 = st.columns(3)
                
                with col1:
                    st.metric("Environmental Impact Score", f"{row['environmental_impact_score']:.3f}")
                
                with col2:
                    st.metric("Total Emissions", f"{row['Total_emissions']:.1f} kg CO₂eq")
                
                with col3:
                    st.metric("Category", row['food_category'])
                
                # Additional details
                if 'Freshwater withdrawals per kilogram (liters per kilogram)' in df.columns:
                    st.write(f"**Water Usage:** {row['Freshwater withdrawals per kilogram (liters per kilogram)']:.0f} liters/kg")
                
                if 'Land use per kilogram (m² per kilogram)' in df.columns:
                    st.write(f"**Land Use:** {row['Land use per kilogram (m² per kilogram)']:.1f} m²/kg")
    
    elif page == "💡 Recommendations":
        st.header("💡 Personalized Recommendations")
        
        st.markdown("Get personalized food recommendations based on your preferences!")
        
        # User preferences
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Your Preferences")
            preferences = {
                'category': st.selectbox(
                    "Food Category:",
                    ['All'] + list(df['food_category'].unique())
                ),
                'sustainability': st.selectbox(
                    "Minimum Sustainability Rating:",
                    ['All', 'Excellent', 'Good', 'Moderate', 'Poor', 'Very Poor']
                ),
                'num_recommendations': st.slider(
                    "Number of Recommendations:",
                    min_value=3,
                    max_value=15,
                    value=5
                )
            }
        
        with col2:
            st.subheader("Recommendation Criteria")
            st.info("""
            **Environmental Impact Score:** Composite metric considering:
            - Greenhouse gas emissions (40%)
            - Water usage (30%)
            - Land use (30%)
            
            **Lower scores = Better for environment**
            """)
        
        # Get recommendations
        if st.button("Get Recommendations", type="primary"):
            recommendations = get_recommendations(df, preferences)
            
            if len(recommendations) > 0:
                st.success(f"Here are your top {len(recommendations)} sustainable food recommendations!")
                
                for idx, (_, row) in enumerate(recommendations.iterrows(), 1):
                    with st.container():
                        st.markdown(f"""
                        <div class="recommendation-card">
                            <h4>#{idx} {row['Food product']}</h4>
                            <p><strong>Category:</strong> {row['food_category']}</p>
                            <p><strong>Sustainability Rating:</strong> {row['sustainability_rating']}</p>
                            <p><strong>Environmental Impact Score:</strong> {row['environmental_impact_score']:.3f}</p>
                            <p><strong>Total Emissions:</strong> {row['Total_emissions']:.1f} kg CO₂eq per kg</p>
                        </div>
                        """, unsafe_allow_html=True)
            else:
                st.warning("No foods match your current criteria. Try adjusting your preferences.")
    
    elif page == "📈 Analysis":
        st.header("📈 Environmental Impact Analysis")
        
        # Analysis options
        analysis_type = st.selectbox(
            "Choose Analysis Type:",
            ["Production Stages Impact", "Category Comparison", "Sustainability Trends"]
        )
        
        if analysis_type == "Production Stages Impact":
            st.subheader("Production Stages Contribution Analysis")
            
            # Production stages analysis
            production_stages = {
                'Land Use Change': 'Land use change',
                'Animal Feed': 'Animal Feed', 
                'Farm': 'Farm',
                'Processing': 'Processing',
                'Transport': 'Transport',
                'Packaging': 'Packging',
                'Retail': 'Retail'
            }
            
            stage_contributions = {}
            for stage_name, column_name in production_stages.items():
                if column_name in df.columns:
                    stage_contributions[stage_name] = df[column_name].mean()
            
            # Create detailed analysis
            col1, col2 = st.columns(2)
            
            with col1:
                st.plotly_chart(create_production_stages_chart(df), use_container_width=True)
            
            with col2:
                st.subheader("Key Insights")
                max_stage = max(stage_contributions, key=stage_contributions.get)
                min_stage = min(stage_contributions, key=stage_contributions.get)
                
                st.info(f"""
                **Highest Impact Stage:** {max_stage} ({stage_contributions[max_stage]:.2f} kg CO₂eq)
                
                **Lowest Impact Stage:** {min_stage} ({stage_contributions[min_stage]:.2f} kg CO₂eq)
                
                **Total Average Impact:** {sum(stage_contributions.values()):.2f} kg CO₂eq
                """)
        
        elif analysis_type == "Category Comparison":
            st.subheader("Food Category Comparison")
            
            # Category analysis
            category_analysis = df.groupby('food_category').agg({
                'environmental_impact_score': ['mean', 'std', 'count'],
                'Total_emissions': 'mean'
            }).round(3)
            
            st.dataframe(category_analysis)
            
            # Visual comparison
            st.plotly_chart(create_environmental_impact_chart(df), use_container_width=True)
        
        elif analysis_type == "Sustainability Trends":
            st.subheader("Sustainability Distribution Analysis")
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.plotly_chart(create_sustainability_distribution(df), use_container_width=True)
            
            with col2:
                # Sustainability statistics
                rating_stats = df['sustainability_rating'].value_counts()
                st.subheader("Sustainability Statistics")
                
                for rating, count in rating_stats.items():
                    percentage = (count / len(df)) * 100
                    st.write(f"**{rating}:** {count} foods ({percentage:.1f}%)")
    
    elif page == "ℹ️ About":
        st.header("ℹ️ About the Food Recommendation System")
        
        st.markdown("""
        ## 🌱 Mission
        This Food Recommendation System helps consumers, businesses, and policymakers make 
        data-driven decisions about food choices based on environmental sustainability metrics.
        
        ## 📊 Data Source
        The system analyzes environmental impacts of food production including:
        - **Greenhouse Gas Emissions** (kg CO₂eq)
        - **Freshwater Withdrawals** (liters)
        - **Land Use** (m²)
        - **Eutrophying Emissions** (gPO₄eq)
        
        ## 🎯 Key Features
        - **Environmental Impact Scoring:** Composite metric considering multiple factors
        - **Sustainability Ratings:** 5-tier system (Excellent to Very Poor)
        - **Category Analysis:** Compare environmental impacts across food categories
        - **Production Stage Analysis:** Understand where environmental impacts occur
        - **Personalized Recommendations:** Get sustainable alternatives based on preferences
        
        ## 🔬 Methodology
        The environmental impact score combines:
        - Greenhouse gas emissions (40% weight)
        - Water usage (30% weight)  
        - Land use (30% weight)
        
        All metrics are normalized to 0-1 scale where lower scores indicate better environmental performance.
        
        ## 🎯 Business Questions Addressed
        1. Which food categories have the highest and lowest environmental impact?
        2. What is the relationship between greenhouse gas emissions and other environmental factors?
        3. How do different food production stages contribute to total environmental impact?
        4. Which foods offer the best environmental efficiency?
        5. What are the trade-offs between different environmental impact categories?
        6. How can we create a comprehensive sustainability scoring system?
        7. What are the most sustainable alternatives within each food category?
        8. How do plant-based foods compare to animal-based foods?
        9. Which environmental factors should be prioritized for different dietary preferences?
        10. How can we develop personalized recommendations based on environmental priorities?
        
        ## 🚀 Technology Stack
        - **Backend:** Python, Pandas, NumPy
        - **Frontend:** Streamlit
        - **Visualizations:** Plotly
        - **Framework:** CRISP-DM (Cross-Industry Standard Process for Data Mining)
        
        ## 📈 Impact
        This system enables:
        - **Consumers:** Make informed sustainable food choices
        - **Food Industry:** Optimize supply chains and product development
        - **Policymakers:** Develop evidence-based sustainability policies
        - **Researchers:** Access comprehensive environmental impact data
        """)
        
        # Contact information
        st.markdown("""
        ---
        **Developed using the CRISP-DM Framework for Data Science Projects**
        
        For questions or suggestions, please refer to the project documentation.
        """)

if __name__ == "__main__":
    main()
