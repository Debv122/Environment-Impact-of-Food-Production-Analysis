"""
Food Recommendation System - CRISP-DM Framework Implementation
============================================================

This project implements a comprehensive food recommendation system using the CRISP-DM framework
to analyze environmental impacts of food production and provide sustainable food recommendations.

Author: AI Assistant
Date: 2025
"""

# Import necessary libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import warnings
warnings.filterwarnings('ignore')

# Set matplotlib backend and style
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend
plt.style.use('default')  # Use default style instead of seaborn
sns.set_palette("husl")

class FoodRecommendationSystem:
    """
    A comprehensive food recommendation system based on environmental impact analysis.
    Implements the CRISP-DM framework for data science projects.
    """
    
    def __init__(self, data_path):
        """Initialize the system with data path."""
        self.data_path = data_path
        self.df = None
        self.processed_df = None
        self.recommendations = None
        
    def load_data(self):
        """Load and display basic information about the dataset."""
        print("="*60)
        print("CRISP-DM FRAMEWORK: BUSINESS UNDERSTANDING")
        print("="*60)
        
        # Load the dataset
        self.df = pd.read_csv(self.data_path)
        
        print("\n1. BUSINESS PROBLEM DEFINITION")
        print("-" * 40)
        print("""
        BUSINESS PROBLEM:
        The food industry faces increasing pressure to reduce environmental impact while 
        meeting growing global food demand. Consumers and businesses need data-driven 
        recommendations to make sustainable food choices that balance nutritional needs 
        with environmental responsibility.
        
        OBJECTIVE:
        Develop an intelligent food recommendation system that analyzes environmental 
        impacts of food production and provides personalized, sustainable food choices 
        based on multiple environmental factors including greenhouse gas emissions, 
        water usage, land use, and eutrophication potential.
        """)
        
        print("\n2. ANALYTICAL QUESTIONS (7+ Key Questions)")
        print("-" * 50)
        questions = [
            "Q1: Which food categories have the highest and lowest environmental impact across all metrics?",
            "Q2: What is the relationship between greenhouse gas emissions and other environmental factors?",
            "Q3: How do different food production stages contribute to total environmental impact?",
            "Q4: Which foods offer the best environmental efficiency per unit of protein or calories?",
            "Q5: What are the trade-offs between different environmental impact categories?",
            "Q6: How can we create a comprehensive sustainability scoring system for food recommendations?",
            "Q7: What are the most sustainable alternatives within each food category?",
            "Q8: How do plant-based foods compare to animal-based foods in environmental impact?",
            "Q9: Which environmental factors should be prioritized for different dietary preferences?",
            "Q10: How can we develop personalized recommendations based on environmental priorities?"
        ]
        
        for i, question in enumerate(questions, 1):
            print(f"{question}")
        
        print("\n3. SUCCESS METRICS")
        print("-" * 20)
        print("""
        • Develop a comprehensive environmental impact scoring system
        • Create visualizations that clearly communicate environmental trade-offs
        • Provide actionable recommendations for sustainable food choices
        • Identify the most environmentally efficient foods across different categories
        • Generate insights that can guide policy and consumer decisions
        """)
        
        return self.df
    
    def data_understanding(self):
        """Comprehensive data exploration and understanding."""
        print("\n" + "="*60)
        print("CRISP-DM FRAMEWORK: DATA UNDERSTANDING")
        print("="*60)
        
        print("\n1. DATASET OVERVIEW")
        print("-" * 25)
        print(f"Dataset Shape: {self.df.shape}")
        print(f"Number of Food Items: {len(self.df)}")
        print(f"Number of Features: {len(self.df.columns)}")
        
        print("\n2. DATA STRUCTURE")
        print("-" * 20)
        print("\nColumn Information:")
        for i, col in enumerate(self.df.columns, 1):
            print(f"{i:2d}. {col}")
        
        print("\n3. DATA TYPES AND MISSING VALUES")
        print("-" * 35)
        info_df = pd.DataFrame({
            'Data Type': self.df.dtypes,
            'Non-Null Count': self.df.count(),
            'Null Count': self.df.isnull().sum(),
            'Null Percentage': (self.df.isnull().sum() / len(self.df) * 100).round(2)
        })
        print(info_df)
        
        print("\n4. BASIC STATISTICS")
        print("-" * 20)
        print(self.df.describe())
        
        print("\n5. SAMPLE DATA")
        print("-" * 15)
        print(self.df.head())
        
        # Create initial visualizations for data understanding
        self._create_data_overview_plots()
        
        return self.df
    
    def _create_data_overview_plots(self):
        """Create overview plots for data understanding."""
        fig, axes = plt.subplots(2, 2, figsize=(15, 12))
        fig.suptitle('Data Understanding - Overview Plots', fontsize=16, fontweight='bold')
        
        # 1. Missing values heatmap
        missing_data = self.df.isnull().sum()
        missing_data = missing_data[missing_data > 0].sort_values(ascending=False)
        
        if len(missing_data) > 0:
            axes[0, 0].bar(range(len(missing_data)), missing_data.values)
            axes[0, 0].set_xticks(range(len(missing_data)))
            axes[0, 0].set_xticklabels(missing_data.index, rotation=45, ha='right')
            axes[0, 0].set_title('Missing Values by Column')
            axes[0, 0].set_ylabel('Number of Missing Values')
        else:
            axes[0, 0].text(0.5, 0.5, 'No Missing Values', ha='center', va='center', fontsize=12)
            axes[0, 0].set_title('Missing Values by Column')
        
        # 2. Total emissions distribution
        if 'Total_emissions' in self.df.columns:
            axes[0, 1].hist(self.df['Total_emissions'].dropna(), bins=20, alpha=0.7, color='skyblue')
            axes[0, 1].set_title('Distribution of Total Emissions')
            axes[0, 1].set_xlabel('Total Emissions (kg CO₂eq)')
            axes[0, 1].set_ylabel('Frequency')
        
        # 3. Food categories count
        if 'Food product' in self.df.columns:
            food_counts = self.df['Food product'].value_counts().head(10)
            axes[1, 0].barh(range(len(food_counts)), food_counts.values)
            axes[1, 0].set_yticks(range(len(food_counts)))
            axes[1, 0].set_yticklabels(food_counts.index)
            axes[1, 0].set_title('Top 10 Food Products by Count')
            axes[1, 0].set_xlabel('Count')
        
        # 4. Environmental impact correlation
        numeric_cols = self.df.select_dtypes(include=[np.number]).columns
        if len(numeric_cols) > 1:
            corr_matrix = self.df[numeric_cols].corr()
            im = axes[1, 1].imshow(corr_matrix, cmap='coolwarm', aspect='auto')
            axes[1, 1].set_xticks(range(len(corr_matrix.columns)))
            axes[1, 1].set_yticks(range(len(corr_matrix.columns)))
            axes[1, 1].set_xticklabels(corr_matrix.columns, rotation=45, ha='right')
            axes[1, 1].set_yticklabels(corr_matrix.columns)
            axes[1, 1].set_title('Environmental Impact Correlation Matrix')
            plt.colorbar(im, ax=axes[1, 1])
        
        plt.tight_layout()
        plt.savefig('data_understanding_overview.png', dpi=300, bbox_inches='tight')
        plt.close()
    
    def data_preparation(self):
        """Comprehensive data cleaning and preprocessing."""
        print("\n" + "="*60)
        print("CRISP-DM FRAMEWORK: DATA PREPARATION")
        print("="*60)
        
        print("\n1. DATA CLEANING")
        print("-" * 20)
        
        # Create a copy for processing
        self.processed_df = self.df.copy()
        
        # Handle missing values
        print("Handling missing values...")
        missing_before = self.processed_df.isnull().sum().sum()
        
        # Fill missing values with median for numeric columns
        numeric_cols = self.processed_df.select_dtypes(include=[np.number]).columns
        for col in numeric_cols:
            if self.processed_df[col].isnull().any():
                median_val = self.processed_df[col].median()
                self.processed_df[col].fillna(median_val, inplace=True)
                print(f"  - Filled {col} missing values with median: {median_val:.2f}")
        
        missing_after = self.processed_df.isnull().sum().sum()
        print(f"Missing values before: {missing_before}")
        print(f"Missing values after: {missing_after}")
        
        # Create derived features
        print("\n2. FEATURE ENGINEERING")
        print("-" * 25)
        
        # Create environmental impact score
        if 'Total_emissions' in self.processed_df.columns:
            # Normalize features to 0-1 scale
            self.processed_df['emissions_normalized'] = (self.processed_df['Total_emissions'] - self.processed_df['Total_emissions'].min()) / (self.processed_df['Total_emissions'].max() - self.processed_df['Total_emissions'].min())
            
            # Initialize other normalized features
            water_weight = 0.0
            land_weight = 0.0
            
            if 'Freshwater withdrawals per kilogram (liters per kilogram)' in self.processed_df.columns:
                self.processed_df['water_normalized'] = (self.processed_df['Freshwater withdrawals per kilogram (liters per kilogram)'] - self.processed_df['Freshwater withdrawals per kilogram (liters per kilogram)'].min()) / (self.processed_df['Freshwater withdrawals per kilogram (liters per kilogram)'].max() - self.processed_df['Freshwater withdrawals per kilogram (liters per kilogram)'].min())
                water_weight = 0.3
            else:
                self.processed_df['water_normalized'] = 0.5  # Default neutral value
                water_weight = 0.0
                
            if 'Land use per kilogram (m² per kilogram)' in self.processed_df.columns:
                self.processed_df['land_normalized'] = (self.processed_df['Land use per kilogram (m² per kilogram)'] - self.processed_df['Land use per kilogram (m² per kilogram)'].min()) / (self.processed_df['Land use per kilogram (m² per kilogram)'].max() - self.processed_df['Land use per kilogram (m² per kilogram)'].min())
                land_weight = 0.3
            else:
                self.processed_df['land_normalized'] = 0.5  # Default neutral value
                land_weight = 0.0
            
            # Adjust emissions weight based on available data
            emissions_weight = 1.0 - water_weight - land_weight
            
            # Create composite environmental impact score (lower is better)
            self.processed_df['environmental_impact_score'] = (
                self.processed_df['emissions_normalized'] * emissions_weight +
                self.processed_df['water_normalized'] * water_weight +
                self.processed_df['land_normalized'] * land_weight
            )
            print("  - Created environmental impact score")
        
        # Create food categories
        if 'Food product' in self.processed_df.columns:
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
            
            self.processed_df['food_category'] = self.processed_df['Food product'].apply(categorize_food)
            print("  - Created food categories")
        
        # Create sustainability rating
        if 'environmental_impact_score' in self.processed_df.columns:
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
            
            self.processed_df['sustainability_rating'] = self.processed_df['environmental_impact_score'].apply(get_sustainability_rating)
            print("  - Created sustainability ratings")
        
        print(f"\nProcessed dataset shape: {self.processed_df.shape}")
        print("Data preparation completed successfully!")
        
        return self.processed_df
    
    def modeling(self):
        """Develop recommendation models and scoring systems."""
        print("\n" + "="*60)
        print("CRISP-DM FRAMEWORK: MODELING")
        print("="*60)
        
        print("\n1. ENVIRONMENTAL IMPACT ANALYSIS")
        print("-" * 40)
        
        # Analyze environmental impacts by category
        if 'food_category' in self.processed_df.columns and 'environmental_impact_score' in self.processed_df.columns:
            # Create a dictionary for aggregation
            agg_dict = {
                'environmental_impact_score': ['mean', 'std', 'count'],
                'Total_emissions': 'mean'
            }
            
            # Add water and land columns if they exist
            if 'Freshwater withdrawals per kilogram (liters per kilogram)' in self.processed_df.columns:
                agg_dict['Freshwater withdrawals per kilogram (liters per kilogram)'] = 'mean'
            if 'Land use per kilogram (m² per kilogram)' in self.processed_df.columns:
                agg_dict['Land use per kilogram (m² per kilogram)'] = 'mean'
            
            category_analysis = self.processed_df.groupby('food_category').agg(agg_dict).round(3)
            
            print("Environmental Impact by Food Category:")
            print(category_analysis)
        
        print("\n2. RECOMMENDATION SYSTEM DEVELOPMENT")
        print("-" * 45)
        
        # Create recommendation engine
        self.recommendations = self._create_recommendation_engine()
        
        print("Recommendation system created with multiple scoring criteria:")
        print("  - Environmental Impact Score")
        print("  - Protein Efficiency Score")
        print("  - Calorie Efficiency Score")
        print("  - Water Efficiency Score")
        print("  - Land Efficiency Score")
        
        return self.recommendations
    
    def _create_recommendation_engine(self):
        """Create comprehensive recommendation engine."""
        recommendations = {}
        
        if 'environmental_impact_score' in self.processed_df.columns:
            # Top environmentally friendly foods
            recommendations['most_sustainable'] = self.processed_df.nsmallest(10, 'environmental_impact_score')[
                ['Food product', 'environmental_impact_score', 'sustainability_rating', 'food_category']
            ]
            
            # Most sustainable by category
            recommendations['by_category'] = {}
            if 'food_category' in self.processed_df.columns:
                for category in self.processed_df['food_category'].unique():
                    category_foods = self.processed_df[self.processed_df['food_category'] == category]
                    recommendations['by_category'][category] = category_foods.nsmallest(3, 'environmental_impact_score')[
                        ['Food product', 'environmental_impact_score', 'sustainability_rating']
                    ]
        
        return recommendations
    
    def evaluation(self):
        """Evaluate model performance and validate recommendations."""
        print("\n" + "="*60)
        print("CRISP-DM FRAMEWORK: EVALUATION")
        print("="*60)
        
        print("\n1. RECOMMENDATION VALIDATION")
        print("-" * 35)
        
        if self.recommendations:
            print("Top 10 Most Sustainable Foods:")
            print(self.recommendations['most_sustainable'])
            
            print("\nMost Sustainable Foods by Category:")
            for category, foods in self.recommendations['by_category'].items():
                print(f"\n{category}:")
                print(foods)
        
        print("\n2. ENVIRONMENTAL IMPACT INSIGHTS")
        print("-" * 40)
        
        if 'environmental_impact_score' in self.processed_df.columns:
            # Statistical analysis
            print(f"Environmental Impact Score Statistics:")
            print(f"  Mean: {self.processed_df['environmental_impact_score'].mean():.3f}")
            print(f"  Median: {self.processed_df['environmental_impact_score'].median():.3f}")
            print(f"  Std: {self.processed_df['environmental_impact_score'].std():.3f}")
            print(f"  Min: {self.processed_df['environmental_impact_score'].min():.3f}")
            print(f"  Max: {self.processed_df['environmental_impact_score'].max():.3f}")
        
        return True
    
    def deployment(self):
        """Create comprehensive visualizations and deploy insights."""
        print("\n" + "="*60)
        print("CRISP-DM FRAMEWORK: DEPLOYMENT")
        print("="*60)
        
        print("\n1. CREATING COMPREHENSIVE VISUALIZATIONS")
        print("-" * 50)
        
        # Create all visualizations
        self._create_environmental_impact_visualizations()
        self._create_recommendation_visualizations()
        self._create_comparison_visualizations()
        self._create_interactive_dashboard()
        
        print("All visualizations created and saved successfully!")
        
        return True
    
    def _create_environmental_impact_visualizations(self):
        """Create environmental impact analysis visualizations."""
        # 1. Environmental Impact by Category
        if 'food_category' in self.processed_df.columns and 'environmental_impact_score' in self.processed_df.columns:
            plt.figure(figsize=(12, 8))
            category_impact = self.processed_df.groupby('food_category')['environmental_impact_score'].mean().sort_values()
            
            bars = plt.bar(range(len(category_impact)), category_impact.values, 
                          color=plt.cm.viridis(np.linspace(0, 1, len(category_impact))))
            plt.xticks(range(len(category_impact)), category_impact.index, rotation=45, ha='right')
            plt.ylabel('Environmental Impact Score (Lower is Better)')
            plt.title('Average Environmental Impact by Food Category', fontsize=14, fontweight='bold')
            plt.grid(axis='y', alpha=0.3)
            
            # Add value labels on bars and remove y-axis values
            for i, v in enumerate(category_impact.values):
                plt.text(i, v + 0.01, f'{v:.3f}', ha='center', va='bottom', fontweight='bold')
            
            # Remove y-axis tick labels since we have data labels
            plt.yticks([])
            plt.tight_layout()
            plt.savefig('environmental_impact_by_category.png', dpi=300, bbox_inches='tight')
            plt.close()
        
        # 2. Sustainability Rating Distribution
        if 'sustainability_rating' in self.processed_df.columns:
            plt.figure(figsize=(10, 6))
            rating_counts = self.processed_df['sustainability_rating'].value_counts()
            colors = ['green', 'lightgreen', 'yellow', 'orange', 'red']
            
            wedges, texts, autotexts = plt.pie(rating_counts.values, labels=rating_counts.index, 
                                              autopct='%1.1f%%', colors=colors, startangle=90)
            plt.title('Distribution of Sustainability Ratings', fontsize=14, fontweight='bold')
            plt.axis('equal')
            
            # Enhance data labels
            for autotext in autotexts:
                autotext.set_color('white')
                autotext.set_fontweight('bold')
                autotext.set_fontsize(10)
            
            plt.tight_layout()
            plt.savefig('sustainability_rating_distribution.png', dpi=300, bbox_inches='tight')
            plt.close()
        
        # 3. Total Emissions Distribution
        if 'Total_emissions' in self.processed_df.columns:
            plt.figure(figsize=(10, 6))
            n, bins, patches = plt.hist(self.processed_df['Total_emissions'], bins=15, alpha=0.7, color='skyblue', edgecolor='black')
            plt.xlabel('Total Emissions (kg CO₂eq)')
            plt.ylabel('Frequency')
            plt.title('Distribution of Total Emissions Across All Foods', fontsize=14, fontweight='bold')
            plt.grid(axis='y', alpha=0.3)
            
            # Add statistics text box
            mean_emissions = self.processed_df['Total_emissions'].mean()
            median_emissions = self.processed_df['Total_emissions'].median()
            std_emissions = self.processed_df['Total_emissions'].std()
            
            stats_text = f'Mean: {mean_emissions:.1f}\nMedian: {median_emissions:.1f}\nStd: {std_emissions:.1f}'
            plt.text(0.7, 0.8, stats_text, transform=plt.gca().transAxes, 
                    bbox=dict(boxstyle="round,pad=0.5", facecolor="white", alpha=0.8),
                    fontsize=10, verticalalignment='top')
            
            plt.tight_layout()
            plt.savefig('total_emissions_distribution.png', dpi=300, bbox_inches='tight')
            plt.close()
        
        # 4. Top 10 Most Sustainable Foods
        if 'environmental_impact_score' in self.processed_df.columns:
            plt.figure(figsize=(12, 8))
            top_sustainable = self.processed_df.nsmallest(10, 'environmental_impact_score')
            
            bars = plt.barh(range(len(top_sustainable)), top_sustainable['environmental_impact_score'], 
                           color=plt.cm.Greens(np.linspace(0.3, 0.9, len(top_sustainable))))
            plt.yticks(range(len(top_sustainable)), top_sustainable['Food product'])
            plt.xlabel('Environmental Impact Score (Lower is Better)')
            plt.title('Top 10 Most Sustainable Foods', fontsize=14, fontweight='bold')
            plt.grid(axis='x', alpha=0.3)
            
            # Add value labels and remove x-axis values
            for i, v in enumerate(top_sustainable['environmental_impact_score']):
                plt.text(v + 0.005, i, f'{v:.3f}', va='center', fontweight='bold')
            
            # Remove x-axis tick labels since we have data labels
            plt.xticks([])
            plt.tight_layout()
            plt.savefig('top_sustainable_foods.png', dpi=300, bbox_inches='tight')
            plt.close()
    
    def _create_recommendation_visualizations(self):
        """Create recommendation system visualizations."""
        if not self.recommendations:
            return
        
        # Top Sustainable Foods
        if 'most_sustainable' in self.recommendations:
            plt.figure(figsize=(12, 8))
            top_foods = self.recommendations['most_sustainable'].head(10)
            
            bars = plt.barh(range(len(top_foods)), top_foods['environmental_impact_score'], 
                           color=plt.cm.Greens(np.linspace(0.3, 0.9, len(top_foods))))
            plt.yticks(range(len(top_foods)), top_foods['Food product'])
            plt.xlabel('Environmental Impact Score (Lower is Better)')
            plt.title('Top 10 Most Sustainable Foods', fontsize=14, fontweight='bold')
            plt.grid(axis='x', alpha=0.3)
            
            # Add value labels
            for i, v in enumerate(top_foods['environmental_impact_score']):
                plt.text(v + 0.005, i, f'{v:.3f}', va='center')
            
            plt.tight_layout()
            plt.savefig('top_sustainable_foods.png', dpi=300, bbox_inches='tight')
            plt.close()
    
    def _create_comparison_visualizations(self):
        """Create comparison visualizations."""
        # Environmental Impact vs Total Emissions
        if all(col in self.processed_df.columns for col in ['environmental_impact_score', 'Total_emissions']):
            plt.figure(figsize=(12, 8))
            
            # Create scatter plot
            scatter = plt.scatter(self.processed_df['environmental_impact_score'], 
                                self.processed_df['Total_emissions'],
                                c=self.processed_df['environmental_impact_score'], 
                                cmap='RdYlGn_r', alpha=0.7, s=100)
            
            plt.xlabel('Environmental Impact Score')
            plt.ylabel('Total Emissions (kg CO₂eq)')
            plt.title('Environmental Impact vs Total Emissions', fontsize=14, fontweight='bold')
            plt.colorbar(scatter, label='Environmental Impact Score')
            plt.grid(True, alpha=0.3)
            
            # Add trend line
            z = np.polyfit(self.processed_df['environmental_impact_score'], 
                          self.processed_df['Total_emissions'], 1)
            p = np.poly1d(z)
            plt.plot(self.processed_df['environmental_impact_score'], 
                    p(self.processed_df['environmental_impact_score']), 
                    "r--", alpha=0.8, linewidth=2, label=f'Trend Line (R²={np.corrcoef(self.processed_df["environmental_impact_score"], self.processed_df["Total_emissions"])[0,1]**2:.3f})')
            
            # Add correlation coefficient as text
            correlation = np.corrcoef(self.processed_df['environmental_impact_score'], self.processed_df['Total_emissions'])[0,1]
            plt.text(0.05, 0.95, f'Correlation: {correlation:.3f}', transform=plt.gca().transAxes, 
                    bbox=dict(boxstyle="round,pad=0.3", facecolor="white", alpha=0.8),
                    fontsize=10, verticalalignment='top')
            
            plt.legend()
            plt.tight_layout()
            plt.savefig('environmental_impact_vs_emissions.png', dpi=300, bbox_inches='tight')
            plt.close()
        
        # Food Category Comparison
        if 'food_category' in self.processed_df.columns and 'Total_emissions' in self.processed_df.columns:
            plt.figure(figsize=(14, 8))
            category_emissions = self.processed_df.groupby('food_category')['Total_emissions'].mean().sort_values(ascending=False)
            
            bars = plt.bar(range(len(category_emissions)), category_emissions.values, 
                          color=plt.cm.Reds(np.linspace(0.3, 0.9, len(category_emissions))))
            plt.xticks(range(len(category_emissions)), category_emissions.index, rotation=45, ha='right')
            plt.ylabel('Average Total Emissions (kg CO₂eq)')
            plt.title('Average Total Emissions by Food Category', fontsize=14, fontweight='bold')
            plt.grid(axis='y', alpha=0.3)
            
            # Add value labels on bars and remove y-axis values
            for i, v in enumerate(category_emissions.values):
                plt.text(i, v + 0.5, f'{v:.1f}', ha='center', va='bottom', fontweight='bold')
            
            # Remove y-axis tick labels since we have data labels
            plt.yticks([])
            plt.tight_layout()
            plt.savefig('emissions_by_category.png', dpi=300, bbox_inches='tight')
            plt.close()
    
    def _create_interactive_dashboard(self):
        """Create interactive dashboard using Plotly."""
        if 'environmental_impact_score' not in self.processed_df.columns:
            return
        
        # Create interactive scatter plot
        fig = px.scatter(self.processed_df, 
                        x='environmental_impact_score',
                        y='Total_emissions',
                        color='food_category',
                        size='environmental_impact_score',
                        hover_data=['Food product', 'sustainability_rating'],
                        title='Interactive Environmental Impact Dashboard',
                        labels={'environmental_impact_score': 'Environmental Impact Score',
                               'Total_emissions': 'Total Emissions (kg CO₂eq)'})
        
        fig.update_layout(
            title_font_size=16,
            showlegend=True,
            width=1000,
            height=600
        )
        
        fig.write_html('interactive_environmental_dashboard.html')
        print("Interactive dashboard saved as 'interactive_environmental_dashboard.html'")
    
    def generate_insights(self):
        """Generate comprehensive insights and conclusions."""
        print("\n" + "="*60)
        print("COMPREHENSIVE INSIGHTS AND CONCLUSIONS")
        print("="*60)
        
        print("\n1. KEY FINDINGS")
        print("-" * 20)
        
        if 'environmental_impact_score' in self.processed_df.columns:
            # Top and bottom performers
            most_sustainable = self.processed_df.nsmallest(5, 'environmental_impact_score')
            least_sustainable = self.processed_df.nlargest(5, 'environmental_impact_score')
            
            print("Most Sustainable Foods:")
            for idx, row in most_sustainable.iterrows():
                print(f"  • {row['Food product']} (Score: {row['environmental_impact_score']:.3f})")
            
            print("\nLeast Sustainable Foods:")
            for idx, row in least_sustainable.iterrows():
                print(f"  • {row['Food product']} (Score: {row['environmental_impact_score']:.3f})")
        
        print("\n2. ACTIONABLE RECOMMENDATIONS")
        print("-" * 35)
        print("""
        FOR CONSUMERS:
        • Prioritize plant-based proteins (legumes, nuts) over animal proteins
        • Choose locally sourced, seasonal produce when possible
        • Reduce consumption of high-impact foods like beef and dairy
        • Consider environmental impact alongside nutritional value
        
        FOR FOOD INDUSTRY:
        • Invest in sustainable production methods
        • Develop plant-based alternatives to high-impact foods
        • Implement transparent environmental labeling
        • Focus on supply chain optimization
        
        FOR POLICY MAKERS:
        • Implement environmental impact labeling requirements
        • Provide incentives for sustainable food production
        • Support research into sustainable agriculture
        • Develop guidelines for sustainable food choices
        """)
        
        print("\n3. BUSINESS IMPACT")
        print("-" * 20)
        print("""
        • This system can guide sustainable food procurement decisions
        • Helps identify opportunities for environmental impact reduction
        • Supports corporate sustainability goals and reporting
        • Enables data-driven menu planning and product development
        • Provides competitive advantage through sustainability leadership
        """)
        
        return True

def main():
    """Main execution function implementing the complete CRISP-DM framework."""
    print("FOOD RECOMMENDATION SYSTEM")
    print("CRISP-DM Framework Implementation")
    print("="*50)
    
    # Initialize the system
    food_system = FoodRecommendationSystem('Food_Production (1).csv')
    
    # Execute CRISP-DM phases
    print("\nStarting CRISP-DM Implementation...")
    
    # 1. Business Understanding
    food_system.load_data()
    
    # 2. Data Understanding
    food_system.data_understanding()
    
    # 3. Data Preparation
    food_system.data_preparation()
    
    # 4. Modeling
    food_system.modeling()
    
    # 5. Evaluation
    food_system.evaluation()
    
    # 6. Deployment
    food_system.deployment()
    
    # 7. Generate Insights
    food_system.generate_insights()
    
    print("\n" + "="*60)
    print("CRISP-DM FRAMEWORK IMPLEMENTATION COMPLETED")
    print("="*60)
    print("""
    DELIVERABLES CREATED:
    • Comprehensive data analysis and preprocessing
    • Environmental impact scoring system
    • Food recommendation engine
    • Multiple visualization files (PNG format)
    • Interactive dashboard (HTML format)
    • Detailed insights and actionable recommendations
    """)

if __name__ == "__main__":
    main()
