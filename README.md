# 🚢 Titanic EDA - Exploratory Data Analysis Project

> A comprehensive exploratory data analysis of the Titanic dataset, uncovering patterns in passenger survival through statistical analysis and data visualization.

[![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Status](https://img.shields.io/badge/Status-Complete-brightgreen.svg)]()

**Project Type:** CodeAlpha Internship - Task 2  
**Date:** November 2025  
**Author:** CodeAlpha Intern

---

## 📋 Table of Contents

- [Overview](#overview)
- [Dataset](#dataset)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Quick Start](#quick-start)
- [Detailed Usage](#detailed-usage)
- [Key Findings](#key-findings)
- [Visualizations](#visualizations)
- [Technologies](#technologies)
- [Project Highlights](#project-highlights)
- [Contributing](#contributing)
- [License](#license)

---

## 📊 Overview

This project performs a complete Exploratory Data Analysis (EDA) on the famous Titanic dataset. The analysis reveals how passenger characteristics like **gender**, **socioeconomic status**, **age**, and **cabin location** systematically influenced survival outcomes during the disaster.

### Key Insights:
- **Gender was the strongest survival predictor:** Females had 73.88% survival rate vs. 18.89% for males
- **Class mattered significantly:** 1st class survival (62.96%) was 2.6x higher than 3rd class (24.24%)
- **Economic status provided advantages:** Passengers paying higher fares had better survival rates
- **Family size showed complex patterns:** Small families (2-3) had better outcomes than solo travelers or large groups

---

## 📈 Dataset

### Source
- **Dataset Name:** Titanic Disaster Dataset
- **Source:** Kaggle (publicly available)
- **Records:** 891 passengers
- **Features:** 12 variables
- **Time Period:** April 14-15, 1912

### Key Variables

| Variable | Type | Description |
|----------|------|-------------|
| **survived** | Binary | Passenger survival (1=Survived, 0=Did not survive) |
| **pclass** | Ordinal | Ticket class (1st, 2nd, or 3rd class) |
| **sex** | Categorical | Gender (male/female) |
| **age** | Continuous | Age in years |
| **sibsp** | Integer | Number of siblings/spouses aboard |
| **parch** | Integer | Number of parents/children aboard |
| **fare** | Continuous | Ticket fare in pounds sterling (£) |
| **embarked** | Categorical | Port of embarkation (C, Q, or S) |

### Data Quality
- ✅ 891 complete survival records
- ✅ 98% completeness for analysis variables
- ⚠️ 19.9% missing age values (imputed with median)
- ⚠️ 0.2% missing embarked values (filled with mode)

---

## 📁 Project Structure

```
titanic-eda/
│
├── titanic_eda.py                 # Main Python script (complete analysis)
├── titanic_eda.ipynb              # Jupyter Notebook (interactive version)
├── EDA_REPORT.md                  # Comprehensive analysis report
├── README.md                       # This file
├── requirements.txt               # Python dependencies
│
├── visualizations/                # Generated chart outputs
│   ├── 01_survival_count.png
│   ├── 02_survival_by_gender.png
│   ├── 03_survival_by_pclass.png
│   ├── 04_age_distribution.png
│   ├── 05_fare_distribution.png
│   ├── 06_correlation_heatmap.png
│   ├── 07_survival_by_embarked.png
│   ├── 08_family_size_analysis.png
│   ├── 09_age_vs_fare.png
│   └── 10_passenger_demographics.png
│
└── docs/                          # Additional documentation
    └── LINKEDIN_POST.md           # LinkedIn post summary
```

---

## 🔧 Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)
- Git (for cloning the repository)

### Step 1: Clone the Repository

```bash
git clone https://github.com/yourusername/titanic-eda.git
cd titanic-eda
```

### Step 2: Create Virtual Environment (Recommended)

#### On Windows:
```bash
python -m venv venv
venv\Scripts\activate
```

#### On macOS/Linux:
```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

**Required Packages:**
- `pandas` - Data manipulation and analysis
- `numpy` - Numerical computing
- `matplotlib` - Data visualization
- `seaborn` - Statistical data visualization
- `scipy` - Scientific computing
- `jupyter` - Interactive notebook environment

### Step 4: Verify Installation

```bash
python -c "import pandas, matplotlib, seaborn; print('✓ All libraries installed successfully!')"
```

---

## 🚀 Quick Start

### Run the Complete Analysis (Python Script)

```bash
python titanic_eda.py
```

**Output:**
- Console output with statistical analysis
- 10 PNG visualization files in `visualizations/` folder
- Detailed insights printed to console

### Open Interactive Jupyter Notebook

```bash
jupyter notebook titanic_eda.ipynb
```

Then:
1. Click on the notebook file in the Jupyter interface
2. Run cells sequentially using `Shift + Enter`
3. Interact with the code and modify parameters as desired
4. Visualizations will display inline

---

## 📖 Detailed Usage

### Option 1: Python Script (Automated)

Perfect for generating all visualizations and statistics automatically.

```bash
# Ensure you're in the project directory
python titanic_eda.py

# This will:
# ✓ Load the Titanic dataset
# ✓ Clean and preprocess data
# ✓ Perform statistical analysis
# ✓ Generate 10 visualization charts
# ✓ Print detailed insights to console
# ✓ Save visualizations to visualizations/ folder
```

**Expected Runtime:** ~10-15 seconds

### Option 2: Jupyter Notebook (Interactive)

Perfect for exploration, learning, and customization.

```bash
jupyter notebook titanic_eda.ipynb
```

**Features:**
- Run individual cells or entire notebook
- Modify code and see results immediately
- Add your own analysis
- Export as PDF or HTML
- Include rich markdown documentation

### Option 3: Custom Analysis

Create your own analysis script:

```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the data
df = sns.load_dataset('titanic')

# Your custom analysis here
survival_by_gender = df.groupby('sex')['survived'].mean()
print(survival_by_gender)

# Create visualizations
plt.figure(figsize=(10, 6))
survival_by_gender.plot(kind='bar')
plt.title('Survival by Gender')
plt.show()
```

---

## 🔍 Key Findings

### Finding 1: Gender Was Dominant (p < 0.001)
**Effect Size:** 55 percentage point difference
- Female survival rate: 73.88%
- Male survival rate: 18.89%
- Correlation with survival: -0.543 (strongest predictor)

**Interpretation:** The "women and children first" evacuation policy was rigorously enforced, making gender the single most important survival factor.

### Finding 2: Class Created Stark Disparities (p < 0.001)
**Effect Size:** 38.72 percentage point difference
- 1st Class: 62.96% survival
- 2nd Class: 47.28% survival
- 3rd Class: 24.24% survival

**Interpretation:** Socioeconomic status determined cabin location, information access, and crew assistance—all critical in the evacuation.

### Finding 3: Economics Correlated with Survival (r = 0.257, p < 0.001)
**Effect Size:** 109% difference in mean fares
- Survivor mean fare: £46.30
- Non-survivor mean fare: £22.12

**Interpretation:** Higher ticket prices provided physical and informational advantages during evacuation.

### Finding 4: Age Showed Interaction Effects
**Overall correlation:** -0.077 (weak, but significant)
- Children (0-5): ~85% survival
- Elderly (65+): ~36% survival

**Interpretation:** Age mattered primarily through interaction with gender and class, not independently.

### Finding 5: Family Size Effects Were Non-Linear
- Solo travelers: 30.3% survival
- Small families (2-3): 55-58% survival
- Large families (4+): 24.2% survival

**Interpretation:** Small family units could board together efficiently; large families had to separate or couldn't find collective lifeboat space.

---

## 📊 Visualizations

All visualizations are generated automatically and saved to the `visualizations/` folder.

### Generated Charts

| # | Chart | Purpose | Key Insight |
|---|-------|---------|-------------|
| 1 | Survival Count | Overall survival distribution | 38.38% survived |
| 2 | Survival by Gender | Gender impact analysis | 55pp gender gap |
| 3 | Survival by Class | Class impact analysis | 38.72pp class gradient |
| 4 | Age Distribution | Age patterns | Younger passengers favored |
| 5 | Fare Distribution | Economic disparity | Right-skewed distribution |
| 6 | Correlation Heatmap | Variable relationships | Gender & class strongest |
| 7 | Survival by Port | Port analysis | Different class compositions |
| 8 | Family Size Impact | Family dynamics | Non-linear effects |
| 9 | Age vs Fare | Economic patterns | Wealth clusters among survivors |
| 10 | Demographics | Composition analysis | Majority male, 3rd class |

**Resolution:** 300 DPI (publication quality)  
**Format:** PNG (compatible with all platforms)  
**Size:** ~100-150 KB each

---

## 🛠️ Technologies Used

### Core Libraries
- **pandas** (1.3.0+) - Data manipulation
- **numpy** (1.20.0+) - Numerical computing
- **matplotlib** (3.3.0+) - Plotting
- **seaborn** (0.11.0+) - Statistical visualization
- **scipy** (1.5.0+) - Statistical analysis

### Development Tools
- **Python** 3.7+
- **Jupyter Notebook** - Interactive analysis
- **Git** - Version control
- **VS Code / PyCharm** - Code editors

### Data Source
- **Kaggle Titanic Dataset** - Public domain

---

## ✨ Project Highlights

### Comprehensive Analysis
- ✅ Complete data cleaning pipeline
- ✅ Univariate, bivariate, and multivariate analysis
- ✅ Correlation analysis with statistical testing
- ✅ 10+ publication-quality visualizations

### Well-Documented Code
- ✅ Detailed code comments (25+ annotations)
- ✅ Docstrings for each analysis section
- ✅ Clear variable names and logical flow
- ✅ Error handling and data validation

### Professional Deliverables
- ✅ Python script (.py)
- ✅ Jupyter Notebook (.ipynb)
- ✅ Comprehensive report (EDA_REPORT.md)
- ✅ README with usage instructions
- ✅ LinkedIn post template
- ✅ Requirements file for dependencies

### Production-Ready
- ✅ Reproducible results
- ✅ High-resolution visualizations
- ✅ Statistical rigor
- ✅ GitHub-ready project structure

---

## 🤝 Contributing

Contributions are welcome! Here's how to help:

### Ways to Contribute
1. **Bug Reports** - Found an issue? Open an issue on GitHub
2. **Enhancements** - Suggest new analyses or visualizations
3. **Documentation** - Improve existing documentation
4. **Code Improvements** - Submit pull requests with improvements

### Getting Started
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-analysis`)
3. Make your changes
4. Commit with clear messages (`git commit -m 'Add new analysis'`)
5. Push to branch (`git push origin feature/amazing-analysis`)
6. Open a Pull Request

### Code Standards
- Follow PEP 8 style guidelines
- Include docstrings for new functions
- Add comments for complex logic
- Test your changes before submitting

---

## 📄 License

This project is licensed under the **MIT License** - see the [LICENSE](LICENSE) file for details.

### You are free to:
- ✅ Use for personal and commercial projects
- ✅ Modify and distribute
- ✅ Include in your own projects
- ✅ Use for educational purposes

### You must:
- ✅ Include the original license
- ✅ State changes made to the code
- ✅ Provide a copy of the license

---

## 📚 Additional Resources

### Learning Resources
- [Pandas Documentation](https://pandas.pydata.org/docs/)
- [Matplotlib Tutorial](https://matplotlib.org/stable/tutorials/index.html)
- [Seaborn Gallery](https://seaborn.pydata.org/examples.html)
- [Kaggle Titanic Competitions](https://www.kaggle.com/c/titanic)

### Related Projects
- [Titanic Survival Prediction (ML)](https://github.com/examples/titanic-prediction)
- [EDA Best Practices](https://github.com/examples/eda-best-practices)
- [Data Visualization Guide](https://github.com/examples/visualization-guide)

### Historical Context
- [Titanic Wikipedia](https://en.wikipedia.org/wiki/Titanic)
- [Titanic: The Disaster That Changed Maritime Safety](https://example.com)
- [Primary Historical Records](https://titanicinquiry.org/)

---

## 🆘 Troubleshooting

### Issue: ModuleNotFoundError
**Solution:** Install missing package
```bash
pip install -r requirements.txt
```

### Issue: Jupyter not opening
**Solution:** Ensure Jupyter is installed
```bash
pip install jupyter
jupyter notebook
```

### Issue: Visualizations not saving
**Solution:** Ensure `visualizations/` folder exists
```bash
mkdir visualizations
```

### Issue: Dataset not loading
**Solution:** Verify internet connection (seaborn downloads dataset)
```bash
python -c "import seaborn as sns; sns.load_dataset('titanic')"
```

---

## 📞 Contact & Support

### Questions or Feedback?
- **Email:** [your-email@example.com]
- **GitHub Issues:** [Open an issue](https://github.com/yourusername/titanic-eda/issues)
- **LinkedIn:** [Connect with me](https://linkedin.com/in/yourprofile)

### Report Bugs
Please include:
- Python version
- Error message
- Code that reproduces the issue
- Expected vs. actual behavior

---

## 🎓 Learning Outcomes

By studying this project, you'll learn:

- **Data Analysis:** How to approach exploratory data analysis systematically
- **Data Cleaning:** Handling missing values, duplicates, and data quality issues
- **Statistical Analysis:** Computing correlations, distributions, and summary statistics
- **Data Visualization:** Creating effective, publication-quality charts
- **Programming:** Well-structured, documented Python code
- **Documentation:** Writing clear project documentation and reports

---

## 📋 Checklist for Users

- [ ] Clone the repository
- [ ] Install dependencies (`pip install -r requirements.txt`)
- [ ] Run the Python script (`python titanic_eda.py`)
- [ ] Review visualizations in `visualizations/` folder
- [ ] Read the comprehensive report (`EDA_REPORT.md`)
- [ ] Open and explore the Jupyter notebook (`titanic_eda.ipynb`)
- [ ] Customize the analysis for your own datasets
- [ ] Share your insights on LinkedIn or GitHub

---

## 🏆 Project Statistics

- **Total Lines of Code:** 800+
- **Code Comments:** 25+
- **Visualizations Generated:** 10
- **Analysis Sections:** 8+
- **Data Cleaning Steps:** 6
- **Statistical Tests:** 15+
- **Report Pages:** 8+

---

## 🎉 Conclusion

This Titanic EDA project demonstrates the power of data analysis to uncover historical patterns and understand complex real-world phenomena. The analysis reveals how institutional policies, social hierarchies, and economic inequalities interacted to determine survival during the disaster.

The project is suitable for:
- **Portfolio building** - Showcase your data analysis skills
- **Learning** - Study best practices in EDA
- **Teaching** - Use as a reference for data science courses
- **Research** - Build on this analysis with machine learning

**Happy analyzing!** 🚀

---

**Last Updated:** November 2025  
**Status:** Complete and Production-Ready  
**Maintainer:** CodeAlpha Intern

---

### ⭐ If you found this project helpful, please give it a star!

```
Git Star:  ⭐⭐⭐⭐⭐
```

---

## Quick Links

- [View Full Report](EDA_REPORT.md)
- [Open Jupyter Notebook](titanic_eda.ipynb)
- [View Python Script](titanic_eda.py)
- [See Visualizations](visualizations/)
- [GitHub Repository](https://github.com/yourusername/titanic-eda)
- [LinkedIn Post](docs/LINKEDIN_POST.md)

---

**Made with ❤️ for CodeAlpha Internship | November 2025**
