# Food Recommendation System - CRISP-DM Framework Implementation

## Project Overview

This project implements a comprehensive **Food Recommendation System** using the **CRISP-DM (Cross-Industry Standard Process for Data Mining)** framework to analyze environmental impacts of food production and provide sustainable food recommendations. The system helps consumers, businesses, and policymakers make data-driven decisions about food choices based on environmental sustainability metrics.

## 🎯 Business Problem

The food industry faces increasing pressure to reduce environmental impact while meeting growing global food demand. This project addresses the critical need for:

- **Data-driven food recommendations** that balance nutritional needs with environmental responsibility
- **Comprehensive environmental impact analysis** across multiple sustainability metrics
- **Actionable insights** for consumers, food industry, and policymakers
- **Sustainable food choice guidance** based on scientific data

## 📊 Dataset Information

**Source**: Environmental impacts of food production dataset  
**Size**: 44 food products with 25 environmental impact metrics  
**Key Metrics**:
- Greenhouse gas emissions (kg CO₂eq)
- Freshwater withdrawals (liters)
- Land use (m²)
- Eutrophying emissions (gPO₄eq)
- Scarcity-weighted water use

## 🔍 Analytical Questions (10 Key Questions)

1. **Q1**: Which food categories have the highest and lowest environmental impact across all metrics?
2. **Q2**: What is the relationship between greenhouse gas emissions and other environmental factors?
3. **Q3**: How do different food production stages contribute to total environmental impact?
4. **Q4**: Which foods offer the best environmental efficiency per unit of protein or calories?
5. **Q5**: What are the trade-offs between different environmental impact categories?
6. **Q6**: How can we create a comprehensive sustainability scoring system for food recommendations?
7. **Q7**: What are the most sustainable alternatives within each food category?
8. **Q8**: How do plant-based foods compare to animal-based foods in environmental impact?
9. **Q9**: Which environmental factors should be prioritized for different dietary preferences?
10. **Q10**: How can we develop personalized recommendations based on environmental priorities?

## 🏗️ CRISP-DM Framework Implementation

### 1. Business Understanding
- **Problem Definition**: Develop sustainable food recommendation system
- **Success Metrics**: Environmental impact scoring, actionable recommendations, policy guidance
- **Stakeholders**: Consumers, food industry, policymakers

### 2. Data Understanding
- **Dataset Exploration**: 44 food products, 25 environmental metrics
- **Data Quality Assessment**: Missing value analysis, data type validation
- **Initial Insights**: Environmental impact distribution, category analysis

### 3. Data Preparation
- **Data Cleaning**: Missing value imputation, outlier handling
- **Feature Engineering**: 
  - Environmental impact score (composite metric)
  - Food categorization (8 categories)
  - Sustainability ratings (5-tier system)
- **Data Transformation**: Normalization, scaling

### 4. Modeling
- **Environmental Impact Analysis**: Category-wise impact assessment
- **Recommendation Engine**: Multi-criteria scoring system
- **Sustainability Scoring**: Weighted environmental metrics

### 5. Evaluation
- **Model Validation**: Recommendation accuracy assessment
- **Performance Metrics**: Environmental impact reduction potential
- **Business Impact**: Sustainability improvement opportunities

### 6. Deployment
- **Visualizations**: Comprehensive environmental impact charts
- **Interactive Dashboard**: Plotly-based exploration tool
- **Recommendations**: Actionable sustainability guidance

## 🚀 Key Features

### Environmental Impact Analysis
- **Multi-metric Assessment**: Greenhouse gases, water use, land use, eutrophication
- **Category Comparison**: 8 food categories analyzed
- **Sustainability Scoring**: 5-tier rating system (Excellent to Very Poor)

### Recommendation System
- **Top Sustainable Foods**: Ranked by environmental impact
- **Category-based Recommendations**: Best options within each food type
- **Trade-off Analysis**: Environmental vs. nutritional considerations

### Data Visualization
- **Environmental Impact Charts**: Category-wise comparisons
- **Sustainability Distribution**: Rating frequency analysis
- **Interactive Dashboard**: Dynamic exploration tool
- **Correlation Analysis**: Environmental metric relationships

## 📈 Results and Insights

### Most Sustainable Foods
1. **Root Vegetables** (Score: 0.300)
2. **Onions & Leeks** (Score: 0.300)
3. **Potatoes** (Score: 0.300)
4. **Other Pulses** (Score: 0.400)
5. **Peas** (Score: 0.400)

### Least Sustainable Foods
1. **Beef (beef herd)** (Score: 0.999)
2. **Lamb & Mutton** (Score: 0.999)
3. **Dark Chocolate** (Score: 0.999)
4. **Coffee** (Score: 0.999)
5. **Cheese** (Score: 0.999)

### Key Findings
- **Plant-based foods** generally have lower environmental impact
- **Animal proteins** show highest environmental footprint
- **Grains and vegetables** offer best sustainability scores
- **Processing stage** contributes significantly to total impact

## 🎯 Actionable Recommendations

### For Consumers
- **Prioritize plant-based proteins** (legumes, nuts) over animal proteins
- **Choose locally sourced, seasonal produce** when possible
- **Reduce consumption** of high-impact foods like beef and dairy
- **Consider environmental impact** alongside nutritional value

### For Food Industry
- **Invest in sustainable production methods**
- **Develop plant-based alternatives** to high-impact foods
- **Implement transparent environmental labeling**
- **Focus on supply chain optimization**

### For Policy Makers
- **Implement environmental impact labeling** requirements
- **Provide incentives** for sustainable food production
- **Support research** into sustainable agriculture
- **Develop guidelines** for sustainable food choices

## 📁 Project Structure

```
Food Recommendation System/
├── Food Recommendation System.py    # Main implementation
├── Food_Production (1).csv         # Dataset
├── About Dataset-environmental impacts of food.pdf  # Documentation
├── README.md                       # This file
├── data_understanding_overview.png # Data exploration plots
├── environmental_impact_by_category.png
├── sustainability_rating_distribution.png
├── top_sustainable_foods.png
├── environmental_impact_vs_emissions.png
└── interactive_environmental_dashboard.html
```

## 🛠️ Technical Implementation

### Dependencies
```python
pandas>=1.3.0
numpy>=1.21.0
matplotlib>=3.4.0
seaborn>=0.11.0
plotly>=5.0.0
streamlit>=1.28.0
```

### Usage Options

#### Option 1: Streamlit Web Application (Recommended)
```bash
# Install requirements
pip install -r requirements.txt

# Run the interactive web app
streamlit run streamlit_app.py

# Or use the launcher script
python run_app.py
```

#### Option 2: Python Script Analysis
```python
# Initialize the system
food_system = FoodRecommendationSystem('Food_Production (1).csv')

# Run complete CRISP-DM analysis
food_system.load_data()
food_system.data_understanding()
food_system.data_preparation()
food_system.modeling()
food_system.evaluation()
food_system.deployment()
food_system.generate_insights()
```

## 🌐 Streamlit Web Application

The interactive web application provides:

### 📊 Dashboard
- **Key Metrics:** Total foods analyzed, average environmental impact, sustainability distribution
- **Interactive Charts:** Environmental impact by category, sustainability ratings, emissions analysis
- **Real-time Insights:** Most sustainable foods, category comparisons

### 🔍 Food Explorer
- **Advanced Filtering:** By category, sustainability rating, environmental impact
- **Sorting Options:** Multiple sorting criteria for comprehensive exploration
- **Detailed Cards:** Individual food analysis with all environmental metrics

### 💡 Personalized Recommendations
- **Custom Preferences:** Filter by category, minimum sustainability rating
- **Smart Recommendations:** AI-powered suggestions based on environmental impact
- **Detailed Analysis:** Complete environmental profile for each recommendation

### 📈 Analysis Tools
- **Production Stages Analysis:** Understand where environmental impacts occur
- **Category Comparison:** Compare environmental impacts across food types
- **Sustainability Trends:** Analyze distribution and patterns

### ℹ️ Educational Content
- **Methodology Explanation:** How environmental impact scores are calculated
- **Business Questions:** All 10 analytical questions with detailed answers
- **Impact Information:** How to use the system for decision-making

## 📊 Generated Visualizations

1. **Data Understanding Overview**: Missing values, distributions, correlations
2. **Environmental Impact by Category**: Bar chart comparing food categories
3. **Sustainability Rating Distribution**: Pie chart of rating frequencies
4. **Top Sustainable Foods**: Horizontal bar chart of best performers
5. **Environmental Impact vs Emissions**: Scatter plot with trend line
6. **Interactive Dashboard**: Plotly-based exploration tool

## 🔬 Methodology

### Environmental Impact Scoring
The composite environmental impact score combines:
- **Greenhouse Gas Emissions** (40% weight)
- **Water Usage** (30% weight)
- **Land Use** (30% weight)

All metrics are normalized to 0-1 scale where lower scores indicate better environmental performance.

### Food Categorization
Foods are classified into 8 categories:
- Animal Protein
- Dairy & Eggs
- Grains & Cereals
- Oils & Sweeteners
- Vegetables
- Fruits
- Legumes & Nuts
- Beverages & Treats

### Sustainability Rating System
- **Excellent** (0.0-0.2): Minimal environmental impact
- **Good** (0.2-0.4): Low environmental impact
- **Moderate** (0.4-0.6): Medium environmental impact
- **Poor** (0.6-0.8): High environmental impact
- **Very Poor** (0.8-1.0): Very high environmental impact

## 📈 Business Impact

This system provides:
- **Data-driven procurement decisions** for food businesses
- **Environmental impact reduction opportunities** identification
- **Corporate sustainability goals** support and reporting
- **Menu planning and product development** guidance
- **Competitive advantage** through sustainability leadership

## 🔮 Future Enhancements

1. **Machine Learning Integration**: Advanced recommendation algorithms
2. **Personalization**: User preference-based recommendations
3. **Real-time Data**: Live environmental impact updates
4. **Mobile Application**: Consumer-friendly interface
5. **API Development**: Integration with existing systems
6. **Nutritional Analysis**: Combined environmental and nutritional scoring

## 📞 Contact and Support

For questions, suggestions, or collaboration opportunities, please refer to the project documentation or contact the development team.

## 📄 License

This project is developed for educational and research purposes. Please ensure proper attribution when using or referencing this work.

---

**Note**: This implementation follows the CRISP-DM framework methodology and provides a comprehensive foundation for sustainable food recommendation systems. The insights generated can guide both individual consumer choices and organizational sustainability strategies.
