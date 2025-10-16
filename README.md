# Crime Data Analysis Project - NCSU ENGR ALDA Fall 2025 P12

This repository contains comprehensive analysis of crime data using Jupyter notebooks. The analysis recreates and extends the visualizations shown in the midway report images, providing interactive and detailed insights into crime patterns.

## 📊 Project Overview

This project analyzes crime data with focus on:
- **Geographic patterns** - Crime distribution across districts
- **Temporal trends** - Crime patterns over time (2014-2024)
- **Crime categories** - Detailed breakdown of crime types
- **Statistical insights** - Correlations, predictions, and advanced analytics
- **Interactive analysis** - Dynamic filtering and exploration tools

## 📁 Repository Structure

```
├── 01_data_exploration.ipynb          # Initial data exploration and structure analysis
├── 02_geographic_analysis.ipynb       # Geographic patterns and district analysis
├── 03_temporal_analysis.ipynb         # Time-based trends and patterns
├── 04_crime_category_analysis.ipynb   # Crime type analysis and pie charts
├── 05_interactive_district_analysis.ipynb  # Interactive filtering by district
├── 06_statistical_analysis.ipynb     # Advanced statistical analysis and modeling
├── Data_Analysis/                     # Original analysis images (1.jpg - 11.jpg)
├── Private/Dataset/                   # Dataset location (dataset.xlsx)
└── README.md                         # This file
```

## 🚀 Getting Started

### Prerequisites

Install required Python packages:

```bash
pip install pandas numpy matplotlib seaborn plotly folium scikit-learn scipy ipywidgets
```

### Running the Analysis

1. **Start with Data Exploration**:
   ```bash
   jupyter notebook 01_data_exploration.ipynb
   ```

2. **Follow the sequence**:
   - Run notebooks in order (01 → 02 → 03 → 04 → 05 → 06)
   - Each notebook builds on insights from previous ones
   - Interactive widgets work best in Jupyter Lab or Jupyter Notebook

3. **Dataset Location**:
   - Ensure `Private/Dataset/dataset.xlsx` is accessible
   - Update file paths if dataset location differs

## 📈 Analysis Components

### 1. Data Exploration (`01_data_exploration.ipynb`)
- **Dataset structure and quality assessment**
- **Missing data analysis**
- **Basic statistical summaries**
- **Data type identification and cleaning**

**Key Outputs**: Dataset summary, data quality report

### 2. Geographic Analysis (`02_geographic_analysis.ipynb`)
- **District-wise crime distribution**
- **Interactive crime mapping** (if coordinates available)
- **Geographic heat maps**
- **District comparison analysis**

**Key Outputs**: District crime summary, interactive maps (HTML files)

### 3. Temporal Analysis (`03_temporal_analysis.ipynb`)
- **Crime trends over years (2014-2024)**
- **Seasonal and monthly patterns**
- **Year-over-year change analysis**
- **District temporal trends**

**Key Outputs**: Yearly/monthly summaries, trend analysis

### 4. Crime Category Analysis (`04_crime_category_analysis.ipynb`)
- **Comprehensive pie charts** (recreating midway report visualizations)
- **Crime type frequency analysis**
- **Crime severity classification**
- **Category trends over time**

**Key Outputs**: Crime category summaries, severity analysis

### 5. Interactive District Analysis (`05_interactive_district_analysis.ipynb`)
- **Dynamic district filtering** (recreating image functionality)
- **District comparison tools**
- **Interactive visualizations**
- **Performance metrics by district**

**Key Outputs**: Interactive widgets, district performance metrics

### 6. Statistical Analysis (`06_statistical_analysis.ipynb`)
- **Correlation analysis**
- **Chi-square tests for associations**
- **Clustering analysis**
- **Predictive modeling**
- **Comprehensive insights report**

**Key Outputs**: Statistical summaries, predictive models, insights report

## 🎯 Key Features

### Interactive Elements
- **District filtering dropdowns** - Select specific districts for analysis
- **Comparison tools** - Side-by-side district comparisons
- **Dynamic visualizations** - Hover, zoom, and pan capabilities
- **Real-time updates** - Charts update based on selections

### Visualizations Recreated
Based on the midway report images:
- ✅ **Geographic crime mapping** (Image 1)
- ✅ **Comprehensive pie charts** (Image 2)
- ✅ **Crime code breakdowns** (Image 3)
- ✅ **Temporal trends** (Image 4)
- ✅ **District filtering interface** (Images 5-11)

### Advanced Analytics
- **Statistical significance testing**
- **Machine learning models**
- **Clustering analysis**
- **Predictive capabilities**
- **Correlation analysis**

## 📊 Expected Outputs

### CSV Files Generated
- `district_crime_summary.csv` - District-level statistics
- `yearly_crime_summary.csv` - Temporal analysis results
- `crime_category_summary.csv` - Crime type analysis
- `statistical_analysis_summary.csv` - Statistical insights
- `district_performance_metrics.csv` - District performance data

### Interactive Files
- `crime_map.html` - Interactive crime location map
- `crime_heatmap.html` - Crime density heat map

### Reports
- `statistical_insights_report.txt` - Comprehensive analysis summary

## 🔧 Customization

### Adapting to Different Datasets
1. **Update column names** in each notebook's "Identify columns" section
2. **Modify file paths** to point to your dataset location
3. **Adjust analysis parameters** based on your data characteristics

### Adding New Analysis
- Each notebook is modular and can be extended
- Add new cells for additional analysis
- Use existing data preparation code as foundation

## 📋 Requirements

### Software
- Python 3.7+
- Jupyter Notebook or JupyterLab
- Web browser (for interactive maps and widgets)

### Python Packages
```
pandas>=1.3.0
numpy>=1.21.0
matplotlib>=3.4.0
seaborn>=0.11.0
plotly>=5.0.0
folium>=0.12.0
scikit-learn>=1.0.0
scipy>=1.7.0
ipywidgets>=7.6.0
```

## 🎓 Educational Value

This project demonstrates:
- **Data science workflow** - From exploration to insights
- **Statistical analysis** - Hypothesis testing, correlations
- **Machine learning** - Classification and clustering
- **Data visualization** - Static and interactive charts
- **Geographic analysis** - Spatial data handling
- **Time series analysis** - Temporal pattern recognition

## 🤝 Contributing

To extend this analysis:
1. Fork the repository
2. Create feature branch
3. Add new analysis notebooks
4. Submit pull request

## 📞 Support

For questions about the analysis:
- Review notebook comments and markdown cells
- Check output files for additional insights
- Refer to individual notebook documentation

## 🏆 Project Completion

All analysis components from the midway report have been successfully implemented:
- ✅ Data exploration and quality assessment
- ✅ Geographic analysis with mapping
- ✅ Temporal trend analysis
- ✅ Crime category breakdowns with pie charts
- ✅ Interactive district filtering
- ✅ Advanced statistical analysis

The notebooks provide a complete framework for crime data analysis that can be adapted for different datasets and extended with additional analysis components.