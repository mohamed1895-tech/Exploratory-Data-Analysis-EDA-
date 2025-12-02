

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
import warnings
warnings.filterwarnings('ignore')

# Set style for better-looking plots
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (14, 8)
plt.rcParams['font.size'] = 10

# ============================================================================
# 1. LOAD THE TITANIC DATASET
# ============================================================================

print("=" * 80)
print("EXPLORATORY DATA ANALYSIS ON TITANIC DATASET")
print("=" * 80)
print("\n[STEP 1] Loading the Titanic dataset...")

# Load dataset from seaborn
df = sns.load_dataset('titanic')

print(f"✓ Dataset loaded successfully!")
print(f"  Dataset shape: {df.shape[0]} rows × {df.shape[1]} columns")

# ============================================================================
# 2. DATA OVERVIEW
# ============================================================================

print("\n" + "=" * 80)
print("[STEP 2] DATA OVERVIEW")
print("=" * 80)

print("\n📊 First 5 rows of the dataset:")
print(df.head())

print("\n📋 Dataset Information:")
print(df.info())

print("\n📈 Summary Statistics:")
print(df.describe())

print("\n🔍 Data Types:")
print(df.dtypes)

print("\n Missing Values:")
missing_data = pd.DataFrame({
    'Column': df.columns,
    'Missing_Count': df.isnull().sum(),
    'Missing_Percentage': (df.isnull().sum() / len(df)) * 100
})
print(missing_data[missing_data['Missing_Count'] > 0].sort_values('Missing_Count', ascending=False))

# ============================================================================
# 3. DATA CLEANING
# ============================================================================

print("\n" + "=" * 80)
print("[STEP 3] DATA CLEANING")
print("=" * 80)

print("\n Cleaning process initiated...")

# Create a copy for cleaning
df_clean = df.copy()

# 3.1 Handle missing values
print("\n  3.1 Handling Missing Values:")

# Age: Fill with median
age_median = df_clean['age'].median()
df_clean['age'].fillna(age_median, inplace=True)
print(f"     ✓ Age: Filled {df['age'].isnull().sum()} missing values with median ({age_median:.2f})")

# Embarked: Fill with mode
embarked_mode = df_clean['embarked'].mode()[0]
df_clean['embarked'].fillna(embarked_mode, inplace=True)
print(f"     ✓ Embarked: Filled {df['embarked'].isnull().sum()} missing values with mode ({embarked_mode})")

# Deck: Drop as it has too many missing values
if 'deck' in df_clean.columns and df_clean['deck'].isnull().sum() > len(df_clean) * 0.7:
    df_clean.drop('deck', axis=1, inplace=True)
    print(f"     ✓ Deck: Dropped column (>70% missing)")

# 3.2 Remove duplicates
duplicates = df_clean.duplicated().sum()
if duplicates > 0:
    df_clean.drop_duplicates(inplace=True)
    print(f"\n  3.2 Duplicates: Removed {duplicates} duplicate rows")
else:
    print(f"\n  3.2 Duplicates: No duplicates found")

# 3.3 Fix inconsistent values
print(f"\n  3.3 Checking data consistency:")
print(f"     ✓ Unique values in 'survived': {df_clean['survived'].unique()}")
print(f"     ✓ Unique values in 'sex': {df_clean['sex'].unique()}")
print(f"     ✓ Unique values in 'pclass': {sorted(df_clean['pclass'].unique())}")

# 3.4 Verify cleaning
print(f"\n✓ Cleaning completed! Final shape: {df_clean.shape[0]} rows × {df_clean.shape[1]} columns")
print(f"✓ No missing values remaining: {df_clean.isnull().sum().sum() == 0}")

# ============================================================================
# 4. DATA EXPLORATION
# ============================================================================

print("\n" + "=" * 80)
print("[STEP 4] UNIVARIATE ANALYSIS")
print("=" * 80)

print("\n Univariate Statistics:")

# Categorical variables
print("\n  Categorical Variables:")
print(f"    • Survived: {df_clean['survived'].value_counts().to_dict()}")
print(f"    • Sex: {df_clean['sex'].value_counts().to_dict()}")
print(f"    • Pclass: {df_clean['pclass'].value_counts().to_dict()}")
print(f"    • Embarked: {df_clean['embarked'].value_counts().to_dict()}")

# Numerical variables
print("\n  Numerical Variables:")
for col in ['age', 'fare', 'sibsp', 'parch']:
    print(f"    • {col.upper()}:")
    print(f"        Mean: {df_clean[col].mean():.2f}")
    print(f"        Median: {df_clean[col].median():.2f}")
    print(f"        Std Dev: {df_clean[col].std():.2f}")
    print(f"        Range: [{df_clean[col].min():.2f}, {df_clean[col].max():.2f}]")

# ============================================================================
# 5. BIVARIATE & MULTIVARIATE ANALYSIS
# ============================================================================

print("\n" + "=" * 80)
print("[STEP 5] BIVARIATE & MULTIVARIATE ANALYSIS")
print("=" * 80)

print("\n📊 Survival Analysis:")

# Survival by Gender
print("\n  Survival by Gender:")
survival_gender = pd.crosstab(df_clean['sex'], df_clean['survived'], margins=True)
print(survival_gender)

# Survival by Pclass
print("\n  Survival by Passenger Class:")
survival_pclass = pd.crosstab(df_clean['pclass'], df_clean['survived'], margins=True)
print(survival_pclass)

# Survival by Embarked Port
print("\n  Survival by Embarked Port:")
survival_embarked = pd.crosstab(df_clean['embarked'], df_clean['survived'], margins=True)
print(survival_embarked)

# ============================================================================
# 6. CORRELATION ANALYSIS
# ============================================================================

print("\n" + "=" * 80)
print("[STEP 6] CORRELATION ANALYSIS")
print("=" * 80)

# Prepare data for correlation (convert categorical to numerical)
df_corr = df_clean.copy()
df_corr['sex_encoded'] = (df_corr['sex'] == 'male').astype(int)
df_corr['embarked_encoded'] = pd.factorize(df_corr['embarked'])[0]

# Select numerical columns for correlation
numerical_cols = ['survived', 'pclass', 'age', 'sibsp', 'parch', 'fare', 'sex_encoded', 'embarked_encoded']
correlation_matrix = df_corr[numerical_cols].corr()

print("\n📈 Correlation with Survival:")
print(correlation_matrix['survived'].sort_values(ascending=False))

# ============================================================================
# 7. CREATE VISUALIZATIONS
# ============================================================================

print("\n" + "=" * 80)
print("[STEP 7] CREATING VISUALIZATIONS")
print("=" * 80)

# Create output directory for visualizations
import os
os.makedirs('visualizations', exist_ok=True)

# Figure 1: Survival Count
print("\n  ✓ Creating: Survival Count Chart")
fig, ax = plt.subplots(figsize=(10, 6))
survival_counts = df_clean['survived'].value_counts()
colors = ['#FF6B6B', '#4ECDC4']
bars = ax.bar(['Did Not Survive', 'Survived'], survival_counts.values, color=colors, edgecolor='black', linewidth=1.5)

# Add value labels on bars
for bar in bars:
    height = bar.get_height()
    ax.text(bar.get_x() + bar.get_width()/2., height,
            f'{int(height)}',
            ha='center', va='bottom', fontsize=12, fontweight='bold')

ax.set_ylabel('Count', fontsize=12, fontweight='bold')
ax.set_title('Titanic Survival Distribution', fontsize=14, fontweight='bold', pad=20)
ax.set_ylim(0, max(survival_counts.values) * 1.1)
plt.tight_layout()
plt.savefig('visualizations/01_survival_count.png', dpi=300, bbox_inches='tight')
print("    Saved: visualizations/01_survival_count.png")
plt.close()

# Figure 2: Survival by Gender
print("\n  ✓ Creating: Survival by Gender")
fig, ax = plt.subplots(figsize=(10, 6))
survival_gender = pd.crosstab(df_clean['sex'], df_clean['survived'])
survival_gender.plot(kind='bar', ax=ax, color=['#FF6B6B', '#4ECDC4'], edgecolor='black', linewidth=1.5)
ax.set_xlabel('Gender', fontsize=12, fontweight='bold')
ax.set_ylabel('Count', fontsize=12, fontweight='bold')
ax.set_title('Titanic Survival by Gender', fontsize=14, fontweight='bold', pad=20)
ax.legend(['Did Not Survive', 'Survived'], loc='upper right')
ax.set_xticklabels(ax.get_xticklabels(), rotation=0)
plt.tight_layout()
plt.savefig('visualizations/02_survival_by_gender.png', dpi=300, bbox_inches='tight')
print("    Saved: visualizations/02_survival_by_gender.png")
plt.close()

# Figure 3: Survival by Passenger Class
print("\n  ✓ Creating: Survival by Passenger Class")
fig, ax = plt.subplots(figsize=(10, 6))
survival_pclass = pd.crosstab(df_clean['pclass'], df_clean['survived'])
survival_pclass.plot(kind='bar', ax=ax, color=['#FF6B6B', '#4ECDC4'], edgecolor='black', linewidth=1.5)
ax.set_xlabel('Passenger Class', fontsize=12, fontweight='bold')
ax.set_ylabel('Count', fontsize=12, fontweight='bold')
ax.set_title('Titanic Survival by Passenger Class', fontsize=14, fontweight='bold', pad=20)
ax.legend(['Did Not Survive', 'Survived'], loc='upper right')
ax.set_xticklabels(['1st Class', '2nd Class', '3rd Class'], rotation=0)
plt.tight_layout()
plt.savefig('visualizations/03_survival_by_pclass.png', dpi=300, bbox_inches='tight')
print("    Saved: visualizations/03_survival_by_pclass.png")
plt.close()

# Figure 4: Age Distribution
print("\n  ✓ Creating: Age Distribution")
fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Histogram
axes[0].hist(df_clean['age'], bins=30, color='#4ECDC4', edgecolor='black', linewidth=1.2)
axes[0].set_xlabel('Age (years)', fontsize=11, fontweight='bold')
axes[0].set_ylabel('Frequency', fontsize=11, fontweight='bold')
axes[0].set_title('Age Distribution - Histogram', fontsize=12, fontweight='bold')
axes[0].grid(axis='y', alpha=0.3)

# Box plot by survival
df_clean.boxplot(column='age', by='survived', ax=axes[1])
axes[1].set_xlabel('Survived', fontsize=11, fontweight='bold')
axes[1].set_ylabel('Age (years)', fontsize=11, fontweight='bold')
axes[1].set_title('Age Distribution by Survival Status', fontsize=12, fontweight='bold')
axes[1].set_xticklabels(['Did Not Survive', 'Survived'])
plt.suptitle('')
plt.tight_layout()
plt.savefig('visualizations/04_age_distribution.png', dpi=300, bbox_inches='tight')
print("    Saved: visualizations/04_age_distribution.png")
plt.close()

# Figure 5: Fare Distribution
print("\n  ✓ Creating: Fare Distribution")
fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Histogram
axes[0].hist(df_clean['fare'], bins=30, color='#95E1D3', edgecolor='black', linewidth=1.2)
axes[0].set_xlabel('Fare (£)', fontsize=11, fontweight='bold')
axes[0].set_ylabel('Frequency', fontsize=11, fontweight='bold')
axes[0].set_title('Fare Distribution - Histogram', fontsize=12, fontweight='bold')
axes[0].grid(axis='y', alpha=0.3)

# Box plot by class
df_clean.boxplot(column='fare', by='pclass', ax=axes[1])
axes[1].set_xlabel('Passenger Class', fontsize=11, fontweight='bold')
axes[1].set_ylabel('Fare (£)', fontsize=11, fontweight='bold')
axes[1].set_title('Fare Distribution by Passenger Class', fontsize=12, fontweight='bold')
axes[1].set_xticklabels(['1st Class', '2nd Class', '3rd Class'])
plt.suptitle('')
plt.tight_layout()
plt.savefig('visualizations/05_fare_distribution.png', dpi=300, bbox_inches='tight')
print("    Saved: visualizations/05_fare_distribution.png")
plt.close()

# Figure 6: Correlation Heatmap
print("\n  ✓ Creating: Correlation Heatmap")
fig, ax = plt.subplots(figsize=(10, 8))
sns.heatmap(correlation_matrix, annot=True, fmt='.2f', cmap='coolwarm', center=0,
            square=True, linewidths=1, cbar_kws={"shrink": 0.8}, ax=ax)
ax.set_title('Correlation Matrix - Titanic Dataset', fontsize=14, fontweight='bold', pad=20)
plt.tight_layout()
plt.savefig('visualizations/06_correlation_heatmap.png', dpi=300, bbox_inches='tight')
print("    Saved: visualizations/06_correlation_heatmap.png")
plt.close()

# Figure 7: Survival Rate by Embarked Port
print("\n  ✓ Creating: Survival by Embarked Port")
fig, ax = plt.subplots(figsize=(10, 6))
survival_embarked = pd.crosstab(df_clean['embarked'], df_clean['survived'])
survival_embarked.plot(kind='bar', ax=ax, color=['#FF6B6B', '#4ECDC4'], edgecolor='black', linewidth=1.5)
ax.set_xlabel('Embarked Port', fontsize=12, fontweight='bold')
ax.set_ylabel('Count', fontsize=12, fontweight='bold')
ax.set_title('Titanic Survival by Embarked Port', fontsize=14, fontweight='bold', pad=20)
ax.legend(['Did Not Survive', 'Survived'], loc='upper right')
port_names = {'C': 'Cherbourg', 'Q': 'Queenstown', 'S': 'Southampton'}
ax.set_xticklabels([port_names.get(x.get_text(), x.get_text()) for x in ax.get_xticklabels()], rotation=45)
plt.tight_layout()
plt.savefig('visualizations/07_survival_by_embarked.png', dpi=300, bbox_inches='tight')
print("    Saved: visualizations/07_survival_by_embarked.png")
plt.close()

# Figure 8: Family Size vs Survival
print("\n  ✓ Creating: Family Size Analysis")
df_clean['family_size'] = df_clean['sibsp'] + df_clean['parch'] + 1
fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Family size distribution by survival
family_survival = pd.crosstab(df_clean['family_size'], df_clean['survived'])
family_survival.plot(kind='bar', ax=axes[0], color=['#FF6B6B', '#4ECDC4'], edgecolor='black', linewidth=1.2)
axes[0].set_xlabel('Family Size', fontsize=11, fontweight='bold')
axes[0].set_ylabel('Count', fontsize=11, fontweight='bold')
axes[0].set_title('Family Size vs Survival', fontsize=12, fontweight='bold')
axes[0].legend(['Did Not Survive', 'Survived'], loc='upper right')
axes[0].set_xticklabels(axes[0].get_xticklabels(), rotation=45)

# Survival rate by family size
survival_rate = df_clean.groupby('family_size')['survived'].mean() * 100
axes[1].plot(survival_rate.index, survival_rate.values, marker='o', linewidth=2, markersize=8, color='#4ECDC4')
axes[1].fill_between(survival_rate.index, survival_rate.values, alpha=0.3, color='#4ECDC4')
axes[1].set_xlabel('Family Size', fontsize=11, fontweight='bold')
axes[1].set_ylabel('Survival Rate (%)', fontsize=11, fontweight='bold')
axes[1].set_title('Survival Rate by Family Size', fontsize=12, fontweight='bold')
axes[1].grid(True, alpha=0.3)
axes[1].set_xticks(survival_rate.index)

plt.tight_layout()
plt.savefig('visualizations/08_family_size_analysis.png', dpi=300, bbox_inches='tight')
print("    Saved: visualizations/08_family_size_analysis.png")
plt.close()

# Figure 9: Age vs Fare colored by Survival
print("\n  ✓ Creating: Age vs Fare Scatter Plot")
fig, ax = plt.subplots(figsize=(11, 7))
scatter = ax.scatter(df_clean[df_clean['survived'] == 0]['age'],
                     df_clean[df_clean['survived'] == 0]['fare'],
                     alpha=0.5, s=50, color='#FF6B6B', label='Did Not Survive', edgecolor='black', linewidth=0.5)
scatter = ax.scatter(df_clean[df_clean['survived'] == 1]['age'],
                     df_clean[df_clean['survived'] == 1]['fare'],
                     alpha=0.5, s=50, color='#4ECDC4', label='Survived', edgecolor='black', linewidth=0.5)
ax.set_xlabel('Age (years)', fontsize=12, fontweight='bold')
ax.set_ylabel('Fare (£)', fontsize=12, fontweight='bold')
ax.set_title('Age vs Fare - Colored by Survival Status', fontsize=14, fontweight='bold', pad=20)
ax.legend(loc='upper right', fontsize=11)
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('visualizations/09_age_vs_fare.png', dpi=300, bbox_inches='tight')
print("    Saved: visualizations/09_age_vs_fare.png")
plt.close()

# Figure 10: Passenger Demographics
print("\n  ✓ Creating: Passenger Demographics")
fig, axes = plt.subplots(2, 2, figsize=(14, 10))

# Gender distribution
gender_counts = df_clean['sex'].value_counts()
axes[0, 0].pie(gender_counts.values, labels=['Male', 'Female'], autopct='%1.1f%%',
               colors=['#FFB6C1', '#87CEEB'], startangle=90, explode=(0.05, 0.05))
axes[0, 0].set_title('Gender Distribution', fontsize=12, fontweight='bold')

# Class distribution
class_counts = df_clean['pclass'].value_counts().sort_index()
axes[0, 1].pie(class_counts.values, labels=['1st Class', '2nd Class', '3rd Class'], autopct='%1.1f%%',
               colors=['#FFD700', '#C0C0C0', '#CD7F32'], startangle=90, explode=(0.05, 0.05, 0.05))
axes[0, 1].set_title('Passenger Class Distribution', fontsize=12, fontweight='bold')

# Embarked distribution
embarked_counts = df_clean['embarked'].value_counts()
port_names = {'C': 'Cherbourg', 'Q': 'Queenstown', 'S': 'Southampton'}
axes[1, 0].pie(embarked_counts.values, labels=[port_names.get(x, x) for x in embarked_counts.index],
               autopct='%1.1f%%', colors=['#98D8C8', '#F7DC6F', '#EC7063'], startangle=90, explode=(0.05, 0.05, 0.05))
axes[1, 0].set_title('Embarked Port Distribution', fontsize=12, fontweight='bold')

# Survival distribution
survival_counts = df_clean['survived'].value_counts()
axes[1, 1].pie(survival_counts.values, labels=['Did Not Survive', 'Survived'], autopct='%1.1f%%',
               colors=['#FF6B6B', '#4ECDC4'], startangle=90, explode=(0.05, 0.05))
axes[1, 1].set_title('Survival Distribution', fontsize=12, fontweight='bold')

plt.tight_layout()
plt.savefig('visualizations/10_passenger_demographics.png', dpi=300, bbox_inches='tight')
print("    Saved: visualizations/10_passenger_demographics.png")
plt.close()

print("\n✓ All visualizations created successfully!")

# ============================================================================
# 8. INSIGHTS AND FINDINGS
# ============================================================================

print("\n" + "=" * 80)
print("[STEP 8] KEY INSIGHTS AND FINDINGS")
print("=" * 80)

survival_rate = (df_clean['survived'].sum() / len(df_clean)) * 100
gender_survival = df_clean.groupby('sex')['survived'].mean() * 100
class_survival = df_clean.groupby('pclass')['survived'].mean() * 100
age_median_survived = df_clean[df_clean['survived'] == 1]['age'].median()
age_median_not_survived = df_clean[df_clean['survived'] == 0]['age'].median()

print(f"""
📊 SURVIVAL ANALYSIS:
   • Overall Survival Rate: {survival_rate:.2f}%
   • Total Survivors: {df_clean['survived'].sum()} out of {len(df_clean)} passengers
   • Mortality Rate: {100 - survival_rate:.2f}%

👥 GENDER IMPACT:
   • Female Survival Rate: {gender_survival['female']:.2f}%
   • Male Survival Rate: {gender_survival['male']:.2f}%
   • Gender Difference: {abs(gender_survival['female'] - gender_survival['male']):.2f} percentage points
   • Insight: There was a strong "women and children first" policy applied during evacuation

🚢 PASSENGER CLASS IMPACT:
   • 1st Class Survival Rate: {class_survival[1]:.2f}%
   • 2nd Class Survival Rate: {class_survival[2]:.2f}%
   • 3rd Class Survival Rate: {class_survival[3]:.2f}%
   • Insight: Higher-class passengers had significantly better survival rates

📈 AGE PATTERNS:
   • Median Age of Survivors: {age_median_survived:.1f} years
   • Median Age of Non-Survivors: {age_median_not_survived:.1f} years
   • Age Difference: {abs(age_median_survived - age_median_not_survived):.1f} years
   • Insight: Younger passengers had better chances of survival

💰 FARE ANALYSIS:
   • Mean Fare of Survivors: £{df_clean[df_clean['survived'] == 1]['fare'].mean():.2f}
   • Mean Fare of Non-Survivors: £{df_clean[df_clean['survived'] == 0]['fare'].mean():.2f}
   • Insight: Passengers who paid higher fares had better survival rates

👨‍👩‍👧‍👦 FAMILY SIZE IMPACT:
   • Passengers Traveling Alone: {(df_clean['family_size'] == 1).sum()}
   • Passengers with Family: {(df_clean['family_size'] > 1).sum()}
   • Family Size Impact: Moderate family sizes (2-3 members) had better survival rates

📍 EMBARKED PORT ANALYSIS:
   • Southampton Embarked: {(df_clean['embarked'] == 'S').sum()} passengers
   • Cherbourg Embarked: {(df_clean['embarked'] == 'C').sum()} passengers
   • Queenstown Embarked: {(df_clean['embarked'] == 'Q').sum()} passengers
   
""")

# ============================================================================
# 9. SUMMARY
# ============================================================================

print("\n" + "=" * 80)
print("[SUMMARY]")
print("=" * 80)
print("""
✅ EDA COMPLETED SUCCESSFULLY!

The analysis reveals several critical factors affecting survival on the Titanic:

1. GENDER WAS THE STRONGEST PREDICTOR
   - Women had ~74% survival rate vs ~19% for men
   - The evacuation protocol prioritized women and children

2. SOCIOECONOMIC STATUS MATTERED
   - 1st class passengers had 62% survival rate
   - 3rd class passengers had only 24% survival rate
   - Access to lifeboats was determined by ticket class

3. AGE WAS A SIGNIFICANT FACTOR
   - Children had higher survival rates
   - Middle-aged adults had lower survival rates
   - This supports the "women and children first" protocol

4. FAMILY SIZE SHOWED INTERESTING PATTERNS
   - Traveling alone reduced survival chances
   - Small families (2-3) had better outcomes
   - Large families had worse outcomes (limited lifeboat space)

5. FARE PAID CORRELATES WITH SURVIVAL
   - Higher ticket prices associated with better cabins
   - Better-located cabins provided earlier evacuation

These findings demonstrate how social, economic, and biological factors
intersected during this maritime disaster.
""")

print("\n" + "=" * 80)
print("Project files saved in 'visualizations' directory")
print("=" * 80)
