import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os
from matplotlib.ticker import FuncFormatter

# Set style for all plots
plt.style.use('seaborn-v0_8-whitegrid')
sns.set_palette("colorblind")
plt.rcParams['figure.figsize'] = (12, 8)
plt.rcParams['font.size'] = 12
plt.rcParams['axes.titlesize'] = 16
plt.rcParams['axes.labelsize'] = 14

# Define paths
data_dir = "../data/csv"
output_dir = "../visualizations"

# Create output directory if it doesn't exist
os.makedirs(output_dir, exist_ok=True)

# Load all datasets
stakeholder_influence = pd.read_csv(os.path.join(data_dir, "stakeholder_influence.csv"))
risk_perception = pd.read_csv(os.path.join(data_dir, "risk_perception.csv"))
economic_vulnerability = pd.read_csv(os.path.join(data_dir, "economic_vulnerability.csv"))
roi_projections = pd.read_csv(os.path.join(data_dir, "roi_projections.csv"))
resilience_multipliers = pd.read_csv(os.path.join(data_dir, "resilience_multipliers.csv"))
business_continuity = pd.read_csv(os.path.join(data_dir, "business_continuity.csv"))
private_investments = pd.read_csv(os.path.join(data_dir, "private_investments.csv"))
stakeholder_engagement = pd.read_csv(os.path.join(data_dir, "stakeholder_engagement.csv"))
implementation_timeline = pd.read_csv(os.path.join(data_dir, "implementation_timeline.csv"))
geographic_coverage = pd.read_csv(os.path.join(data_dir, "geographic_coverage.csv"))

# Load analysis outputs
analysis_dir = "../analysis/outputs"
country_investment = pd.read_csv(os.path.join(analysis_dir, "country_investment_summary.csv"))
yearly_investment = pd.read_csv(os.path.join(analysis_dir, "yearly_investment_summary.csv"))
investment_trend = pd.read_csv(os.path.join(analysis_dir, "investment_trend_analysis.csv"))
influence_evolution = pd.read_csv(os.path.join(analysis_dir, "stakeholder_influence_evolution.csv"))
risk_evolution = pd.read_csv(os.path.join(analysis_dir, "risk_perception_evolution.csv"))
correlation_matrix = pd.read_csv(os.path.join(analysis_dir, "correlation_matrix.csv"), index_col=0)
investment_regression = pd.read_csv(os.path.join(analysis_dir, "investment_regression_tidy.csv"))
continuity_regression = pd.read_csv(os.path.join(analysis_dir, "continuity_regression_tidy.csv"))

# Helper function to format euros
def euros(x, pos):
    return f'€{x:,.0f}'

euro_formatter = FuncFormatter(euros)

# 1. STAKEHOLDER ANALYSIS VISUALIZATIONS
# ------------------------------------------------------------------------

# 1.1 Stakeholder Influence Evolution Over Time
plt.figure(figsize=(14, 8))
stakeholder_types = stakeholder_influence['Stakeholder_Type'].unique()
colors = sns.color_palette("colorblind", len(stakeholder_types))

for i, stakeholder in enumerate(stakeholder_types):
    data = stakeholder_influence[stakeholder_influence['Stakeholder_Type'] == stakeholder]
    yearly_avg = data.groupby('Year')['Influence_Rating'].mean()
    plt.plot(yearly_avg.index, yearly_avg.values, marker='o', linewidth=2.5, 
             label=stakeholder, color=colors[i])

plt.title('Evolution of Stakeholder Influence (2018-2022)', fontweight='bold')
plt.xlabel('Year')
plt.ylabel('Average Influence Rating (1-5 scale)')
plt.grid(True, alpha=0.3)
plt.legend(title='Stakeholder Type', bbox_to_anchor=(1.05, 1), loc='upper left')
plt.tight_layout()
plt.savefig(os.path.join(output_dir, 'stakeholder_influence_evolution.png'), dpi=300, bbox_inches='tight')
plt.close()

# 1.2 Stakeholder Influence by Country (Final Year)
final_year = stakeholder_influence['Year'].max()
final_year_data = stakeholder_influence[stakeholder_influence['Year'] == final_year]

plt.figure(figsize=(16, 10))
ax = sns.barplot(x='Country', y='Influence_Rating', hue='Stakeholder_Type', 
                data=final_year_data, palette="colorblind")
plt.title(f'Stakeholder Influence by Country ({final_year})', fontweight='bold')
plt.xlabel('Country')
plt.ylabel('Influence Rating (1-5 scale)')
plt.legend(title='Stakeholder Type', bbox_to_anchor=(1.05, 1), loc='upper left')
plt.grid(True, alpha=0.3, axis='y')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(os.path.join(output_dir, 'stakeholder_influence_by_country.png'), dpi=300, bbox_inches='tight')
plt.close()

# 1.3 Stakeholder Engagement Rates Over Time
plt.figure(figsize=(14, 8))
for i, stakeholder in enumerate(stakeholder_types):
    data = stakeholder_engagement[stakeholder_engagement['Stakeholder_Type'] == stakeholder]
    yearly_avg = data.groupby('Year')['Engagement_Rate'].mean()
    plt.plot(yearly_avg.index, yearly_avg.values, marker='o', linewidth=2.5, 
             label=stakeholder, color=colors[i])

plt.title('Evolution of Stakeholder Engagement Rates (2018-2022)', fontweight='bold')
plt.xlabel('Year')
plt.ylabel('Average Engagement Rate (0-1)')
plt.grid(True, alpha=0.3)
plt.legend(title='Stakeholder Type', bbox_to_anchor=(1.05, 1), loc='upper left')
plt.tight_layout()
plt.savefig(os.path.join(output_dir, 'stakeholder_engagement_evolution.png'), dpi=300, bbox_inches='tight')
plt.close()

# 1.4 Private Business Influence vs Engagement Correlation
private_business_data = stakeholder_influence[stakeholder_influence['Stakeholder_Type'] == 'Private Businesses']
private_business_engagement = stakeholder_engagement[stakeholder_engagement['Stakeholder_Type'] == 'Private Businesses']

merged_data = pd.merge(
    private_business_data[['Country', 'Year', 'Influence_Rating']],
    private_business_engagement[['Country', 'Year', 'Engagement_Rate']],
    on=['Country', 'Year']
)

plt.figure(figsize=(12, 10))
sns.scatterplot(data=merged_data, x='Engagement_Rate', y='Influence_Rating', 
                hue='Country', size='Year', sizes=(100, 200), alpha=0.7)
plt.title('Private Business Influence vs. Engagement Rate', fontweight='bold')
plt.xlabel('Engagement Rate (0-1)')
plt.ylabel('Influence Rating (1-5 scale)')
plt.grid(True, alpha=0.3)
plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
plt.tight_layout()
plt.savefig(os.path.join(output_dir, 'private_business_influence_vs_engagement.png'), dpi=300, bbox_inches='tight')
plt.close()

# 2. ECONOMIC IMPACT CHARTS
# ------------------------------------------------------------------------

# 2.1 Private Investment by Country
plt.figure(figsize=(14, 8))
ax = sns.barplot(x='Country', y='Total_Investment', data=country_investment.sort_values('Total_Investment', ascending=False))
ax.yaxis.set_major_formatter(euro_formatter)
plt.title('Total Private Investment Mobilized by Country (2018-2022)', fontweight='bold')
plt.xlabel('Country')
plt.ylabel('Total Investment')
plt.grid(True, alpha=0.3, axis='y')
plt.xticks(rotation=45)

# Add value labels on top of bars
for p in ax.patches:
    ax.annotate(f'€{p.get_height():,.0f}', 
                (p.get_x() + p.get_width() / 2., p.get_height()), 
                ha = 'center', va = 'bottom', rotation=0, xytext=(0, 5), 
                textcoords='offset points')

plt.tight_layout()
plt.savefig(os.path.join(output_dir, 'private_investment_by_country.png'), dpi=300, bbox_inches='tight')
plt.close()

# 2.2 Private Investment Evolution Over Time
plt.figure(figsize=(14, 8))
ax = plt.subplot(111)
bars = ax.bar(investment_trend['Year'], investment_trend['Total_Investment'], color='steelblue')
ax.set_title('Total Private Investment Evolution (2018-2022)', fontweight='bold')
ax.set_xlabel('Year')
ax.set_ylabel('Total Investment')
ax.yaxis.set_major_formatter(euro_formatter)
ax.grid(True, alpha=0.3, axis='y')

# Add value labels on top of bars
for bar in bars:
    height = bar.get_height()
    ax.text(bar.get_x() + bar.get_width()/2., height + 50000,
            f'€{height:,.0f}', ha='center', va='bottom', rotation=0)

# Add growth rate line on secondary y-axis
ax2 = ax.twinx()
growth_data = investment_trend.dropna(subset=['Growth_Rate'])
line = ax2.plot(growth_data['Year'], growth_data['Growth_Rate'], 'ro-', linewidth=2.5, label='Growth Rate')
ax2.set_ylabel('Growth Rate (%)')
ax2.grid(False)

# Add value labels for growth rate
for i, row in growth_data.iterrows():
    ax2.annotate(f'{row["Growth_Rate"]:.1f}%', 
                xy=(row['Year'], row['Growth_Rate']),
                xytext=(0, 10), textcoords='offset points',
                ha='center', va='bottom', color='darkred')

# Combine legends
lines, labels = ax.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax2.legend(lines + lines2, labels + labels2, loc='upper left')

plt.tight_layout()
plt.savefig(os.path.join(output_dir, 'private_investment_evolution.png'), dpi=300, bbox_inches='tight')
plt.close()

# 2.3 Economic Vulnerability Indices Over Time
plt.figure(figsize=(14, 10))
sectors = economic_vulnerability['Sector'].unique()
colors = sns.color_palette("colorblind", len(sectors))

for i, sector in enumerate(sectors):
    data = economic_vulnerability[economic_vulnerability['Sector'] == sector]
    yearly_avg = data.groupby('Year')['Vulnerability_Index'].mean()
    plt.plot(yearly_avg.index, yearly_avg.values, marker='o', linewidth=2.5, 
             label=sector, color=colors[i])

plt.title('Economic Vulnerability Indices by Sector (2018-2022)', fontweight='bold')
plt.xlabel('Year')
plt.ylabel('Vulnerability Index (0-100)')
plt.grid(True, alpha=0.3)
plt.legend(title='Sector', bbox_to_anchor=(1.05, 1), loc='upper left')
plt.tight_layout()
plt.savefig(os.path.join(output_dir, 'economic_vulnerability_evolution.png'), dpi=300, bbox_inches='tight')
plt.close()

# 2.4 ROI Projections by Investment Type
plt.figure(figsize=(14, 10))
investment_types = roi_projections['Investment_Type'].unique()
colors = sns.color_palette("colorblind", len(investment_types))

for i, inv_type in enumerate(investment_types):
    data = roi_projections[roi_projections['Investment_Type'] == inv_type]
    yearly_avg = data.groupby('Year')['ROI_Ratio'].mean()
    plt.plot(yearly_avg.index, yearly_avg.values, marker='o', linewidth=2.5, 
             label=inv_type, color=colors[i])

plt.title('Return on Investment Projections by Type (2018-2022)', fontweight='bold')
plt.xlabel('Year')
plt.ylabel('ROI Ratio')
plt.grid(True, alpha=0.3)
plt.legend(title='Investment Type', bbox_to_anchor=(1.05, 1), loc='upper left')
plt.tight_layout()
plt.savefig(os.path.join(output_dir, 'roi_projections_evolution.png'), dpi=300, bbox_inches='tight')
plt.close()

# 2.5 Infrastructure Resilience Multipliers
plt.figure(figsize=(14, 10))
infrastructure_types = resilience_multipliers['Infrastructure_Type'].unique()
colors = sns.color_palette("colorblind", len(infrastructure_types))

for i, infra_type in enumerate(infrastructure_types):
    data = resilience_multipliers[resilience_multipliers['Infrastructure_Type'] == infra_type]
    yearly_avg = data.groupby('Year')['Resilience_Multiplier'].mean()
    plt.plot(yearly_avg.index, yearly_avg.values, marker='o', linewidth=2.5, 
             label=infra_type, color=colors[i])

plt.title('Infrastructure Resilience Multipliers (2018-2022)', fontweight='bold')
plt.xlabel('Year')
plt.ylabel('Resilience Multiplier (€1 invested saves €X)')
plt.grid(True, alpha=0.3)
plt.legend(title='Infrastructure Type', bbox_to_anchor=(1.05, 1), loc='upper left')
plt.tight_layout()
plt.savefig(os.path.join(output_dir, 'infrastructure_resilience_multipliers.png'), dpi=300, bbox_inches='tight')
plt.close()

# 3. COUNTRY COMPARISON GRAPHS
# ------------------------------------------------------------------------

# 3.1 Business Continuity Improvement by Country
# Calculate improvement from first to last year for each country
first_year_data = business_continuity.groupby(['Country', 'Year']).agg({'Projected_Downtime_Days': 'mean'}).reset_index()
first_year_data = first_year_data.sort_values('Year').groupby('Country').first().reset_index()
first_year_data = first_year_data.rename(columns={'Projected_Downtime_Days': 'Initial_Downtime', 'Year': 'Initial_Year'})

last_year_data = business_continuity.groupby(['Country', 'Year']).agg({'Projected_Downtime_Days': 'mean'}).reset_index()
last_year_data = last_year_data.sort_values('Year').groupby('Country').last().reset_index()
last_year_data = last_year_data.rename(columns={'Projected_Downtime_Days': 'Final_Downtime', 'Year': 'Final_Year'})

continuity_improvement = pd.merge(first_year_data, last_year_data, on='Country')
continuity_improvement['Improvement_Days'] = continuity_improvement['Initial_Downtime'] - continuity_improvement['Final_Downtime']
continuity_improvement['Improvement_Percent'] = (continuity_improvement['Improvement_Days'] / continuity_improvement['Initial_Downtime']) * 100
continuity_improvement = continuity_improvement.sort_values('Improvement_Percent', ascending=False)

plt.figure(figsize=(14, 8))
ax = sns.barplot(x='Country', y='Improvement_Percent', data=continuity_improvement, palette='viridis')
plt.title('Business Continuity Improvement by Country (2018-2022)', fontweight='bold')
plt.xlabel('Country')
plt.ylabel('Downtime Reduction (%)')
plt.grid(True, alpha=0.3, axis='y')
plt.xticks(rotation=45)

# Add value labels on top of bars
for p in ax.patches:
    ax.annotate(f'{p.get_height():.1f}%', 
                (p.get_x() + p.get_width() / 2., p.get_height()), 
                ha = 'center', va = 'bottom', rotation=0, xytext=(0, 5), 
                textcoords='offset points')

plt.tight_layout()
plt.savefig(os.path.join(output_dir, 'business_continuity_improvement.png'), dpi=300, bbox_inches='tight')
plt.close()

# 3.2 Risk Perception Comparison Across Countries
final_year = risk_perception['Year'].max()
final_year_risk = risk_perception[risk_perception['Year'] == final_year]

plt.figure(figsize=(16, 10))
ax = sns.barplot(x='Country', y='Risk_Perception', hue='Risk_Category', 
                data=final_year_risk, palette="colorblind")
plt.title(f'Risk Perception by Country and Category ({final_year})', fontweight='bold')
plt.xlabel('Country')
plt.ylabel('Risk Perception (1-7 scale)')
plt.legend(title='Risk Category', bbox_to_anchor=(1.05, 1), loc='upper left')
plt.grid(True, alpha=0.3, axis='y')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(os.path.join(output_dir, 'risk_perception_by_country.png'), dpi=300, bbox_inches='tight')
plt.close()

# 3.3 Geographic Coverage Comparison
final_year_coverage = geographic_coverage[geographic_coverage['Year'] == geographic_coverage['Year'].max()]
final_year_coverage = final_year_coverage.sort_values('Coverage_Percentage', ascending=False)

plt.figure(figsize=(14, 8))
ax = sns.barplot(x='Country', y='Coverage_Percentage', data=final_year_coverage, palette='viridis')
plt.title(f'Geographic Coverage by Country ({final_year_coverage["Year"].iloc[0]})', fontweight='bold')
plt.xlabel('Country')
plt.ylabel('Coverage Percentage (%)')
plt.grid(True, alpha=0.3, axis='y')
plt.xticks(rotation=45)

# Add value labels on top of bars
for p in ax.patches:
    ax.annotate(f'{p.get_height():.1f}%', 
                (p.get_x() + p.get_width() / 2., p.get_height()), 
                ha = 'center', va = 'bottom', rotation=0, xytext=(0, 5), 
                textcoords='offset points')

plt.tight_layout()
plt.savefig(os.path.join(output_dir, 'geographic_coverage_by_country.png'), dpi=300, bbox_inches='tight')
plt.close()

# 3.4 Implementation Timeline Comparison
implementation_timeline['Time_Saved_Percent'] = implementation_timeline['Time_Saved_Percent'].astype(float)
avg_time_saved = implementation_timeline.groupby('Country')['Time_Saved_Percent'].mean().reset_index()
avg_time_saved = avg_time_saved.sort_values('Time_Saved_Percent', ascending=False)

plt.figure(figsize=(14, 8))
ax = sns.barplot(x='Country', y='Time_Saved_Percent', data=avg_time_saved, palette='viridis')
plt.title('Implementation Timeline Acceleration by Country', fontweight='bold')
plt.xlabel('Country')
plt.ylabel('Time Saved (%)')
plt.grid(True, alpha=0.3, axis='y')
plt.xticks(rotation=45)

# Add value labels on top of bars
for p in ax.patches:
    ax.annotate(f'{p.get_height():.1f}%', 
                (p.get_x() + p.get_width() / 2., p.get_height()), 
                ha = 'center', va = 'bottom', rotation=0, xytext=(0, 5), 
                textcoords='offset points')

plt.tight_layout()
plt.savefig(os.path.join(output_dir, 'implementation_timeline_acceleration.png'), dpi=300, bbox_inches='tight')
plt.close()

# 4. PROJECT TARGET ACHIEVEMENT VISUALIZATIONS
# ------------------------------------------------------------------------

# 4.1 Target vs. Actual Municipalities Coverage
final_year_coverage = geographic_coverage[geographic_coverage['Year'] == geographic_coverage['Year'].max()]
final_year_coverage = final_year_coverage.sort_values('Target_Exceeded_By', ascending=False)

plt.figure(figsize=(14, 8))
x = np.arange(len(final_year_coverage))
width = 0.35

fig, ax = plt.subplots(figsize=(14, 8))
rects1 = ax.bar(x - width/2, final_year_coverage['Target_Municipalities'], width, label='Target', color='lightblue')
rects2 = ax.bar(x + width/2, final_year_coverage['Actual_Municipalities'], width, label='Actual', color='darkblue')

ax.set_title('Target vs. Actual Municipalities Coverage by Country', fontweight='bold')
ax.set_xlabel('Country')
ax.set_ylabel('Number of Municipalities')
ax.set_xticks(x)
ax.set_xticklabels(final_year_coverage['Country'], rotation=45)
ax.legend()
ax.grid(True, alpha=0.3, axis='y')

# Add percentage exceeded labels
for i, row in enumerate(final_year_coverage.itertuples()):
    if row.Target_Exceeded_By > 0:
        color = 'green'
        sign = '+'
    else:
        color = 'red'
        sign = ''
    ax.annotate(f'{sign}{row.Target_Exceeded_By:.1f}%', 
                xy=(i + width/2, row.Actual_Municipalities),
                xytext=(0, 5), textcoords='offset points',
                ha='center', va='bottom', color=color, fontweight='bold')

plt.tight_layout()
plt.savefig(os.path.join(output_dir, 'target_vs_actual_municipalities.png'), dpi=300, bbox_inches='tight')
plt.close()

# 4.2 Implementation Timeline Achievement
implementation_phases = implementation_timeline['Implementation_Phase'].unique()
avg_target = implementation_timeline.groupby('Implementation_Phase')['Target_Months'].mean().reset_index()
avg_actual = implementation_timeline.groupby('Implementation_Phase')['Actual_Months'].mean().reset_index()
timeline_data = pd.merge(avg_target, avg_actual, on='Implementation_Phase')
timeline_data['Time_Saved_Percent'] = ((timeline_data['Target_Months'] - timeline_data['Actual_Months']) / timeline_data['Target_Months']) * 100

# Sort by implementation sequence
phase_order = [
    "Stakeholder Mapping",
    "Risk Assessment",
    "Framework Development",
    "Pilot Implementation",
    "Full Implementation",
    "Monitoring & Evaluation"
]
timeline_data['Implementation_Phase'] = pd.Categorical(
    timeline_data['Implementation_Phase'], 
    categories=phase_order, 
    ordered=True
)
timeline_data = timeline_data.sort_values('Implementation_Phase')

plt.figure(figsize=(14, 8))
x = np.arange(len(timeline_data))
width = 0.35

fig, ax = plt.subplots(figsize=(14, 8))
rects1 = ax.bar(x - width/2, timeline_data['Target_Months'], width, label='Target', color='lightblue')
rects2 = ax.bar(x + width/2, timeline_data['Actual_Months'], width, label='Actual', color='darkblue')

ax.set_title('Implementation Timeline Achievement by Phase', fontweight='bold')
ax.set_xlabel('Implementation Phase')
ax.set_ylabel('Months')
ax.set_xticks(x)
ax.set_xticklabels(timeline_data['Implementation_Phase'], rotation=45)
ax.legend()
ax.grid(True, alpha=0.3, axis='y')

# Add time saved percentage labels
for i, row in enumerate(timeline_data.itertuples()):
    ax.annotate(f'-{row.Time_Saved_Percent:.1f}%', 
                xy=(i + width/2, row.Actual_Months),
                xytext=(0, 5), textcoords='offset points',
                ha='center', va='bottom', color='green', fontweight='bold')

plt.tight_layout()
plt.savefig(os.path.join(output_dir, 'implementation_timeline_achievement.png'), dpi=300, bbox_inches='tight')
plt.close()

# 4.3 Private Investment Target Achievement
# Calculate total investment vs target (€1.6M target, achieved €2M+)
total_investment = private_investments['Private_Investment_EUR'].sum()
target_investment = 1600000  # €1.6M target
investment_exceeded_by = ((total_investment - target_investment) / target_investment) * 100

plt.figure(figsize=(10, 8))
x = ['Target', 'Achieved']
y = [target_investment, total_investment]
colors = ['lightblue', 'darkblue']

ax = plt.subplot(111)
bars = ax.bar(x, y, color=colors, width=0.5)
ax.set_title('Private Investment Target Achievement', fontweight='bold')
ax.set_ylabel('Investment (EUR)')
ax.yaxis.set_major_formatter(euro_formatter)
ax.grid(True, alpha=0.3, axis='y')

# Add value labels on top of bars
for bar in bars:
    height = bar.get_height()
    ax.text(bar.get_x() + bar.get_width()/2., height + 50000,
            f'€{height:,.0f}', ha='center', va='bottom', rotation=0)

# Add exceeded by percentage
ax.annotate(f'+{investment_exceeded_by:.1f}%', 
            xy=(1, total_investment),
            xytext=(0, -30), textcoords='offset points',
            ha='center', va='top', color='green', fontweight='bold', fontsize=14)

plt.tight_layout()
plt.savefig(os.path.join(output_dir, 'investment_target_achievement.png'), dpi=300, bbox_inches='tight')
plt.close()

# 4.4 Overall Project Targets Achievement
targets = ['Private Investment', 'Geographic Coverage', 'Implementation Timeline', 'Stakeholder Engagement']
target_values = [25, 25, 25, 25]  # All targets were to exceed by 25%

# Calculate actual achievements
actual_values = [
    investment_exceeded_by,
    geographic_coverage['Target_Exceeded_By'].mean(),
    implementation_timeline['Time_Saved_Percent'].mean(),
    ((stakeholder_engagement[stakeholder_engagement['Year'] == stakeholder_engagement['Year'].max()]['Engagement_Rate'].mean() / 
      stakeholder_engagement[stakeholder_engagement['Year'] == stakeholder_engagement['Year'].min()]['Engagement_Rate'].mean()) - 1) * 100
]

plt.figure(figsize=(14, 10))
x = np.arange(len(targets))
width = 0.35

fig, ax = plt.subplots(figsize=(14, 10))
rects1 = ax.bar(x - width/2, target_values, width, label='Target', color='lightblue')
rects2 = ax.bar(x + width/2, actual_values, width, label='Actual', color='darkblue')

ax.set_title('Overall Project Targets Achievement', fontweight='bold')
ax.set_xlabel('Target Category')
ax.set_ylabel('Exceeded by (%)')
ax.set_xticks(x)
ax.set_xticklabels(targets)
ax.legend()
ax.grid(True, alpha=0.3, axis='y')

# Add value labels on top of bars
for i, v in enumerate(actual_values):
    color = 'green' if v >= target_values[i] else 'red'
    ax.text(i + width/2, v + 1, f'{v:.1f}%', ha='center', va='bottom', fontweight='bold', color=color)

plt.tight_layout()
plt.savefig(os.path.join(output_dir, 'overall_targets_achievement.png'), dpi=300, bbox_inches='tight')
plt.close()

# 5. STATISTICAL ANALYSIS VISUALIZATIONS
# ------------------------------------------------------------------------

# 5.1 Correlation Heatmap
plt.figure(figsize=(12, 10))
mask = np.triu(np.ones_like(correlation_matrix, dtype=bool))
sns.heatmap(correlation_matrix, annot=True, fmt=".2f", cmap="coolwarm", mask=mask, 
            vmin=-1, vmax=1, center=0, square=True, linewidths=.5)
plt.title('Correlation Matrix of Key Variables', fontweight='bold')
plt.tight_layout()
plt.savefig(os.path.join(output_dir, 'correlation_heatmap.png'), dpi=300, bbox_inches='tight')
plt.close()

# 5.2 Regression Results Visualization - Investment Model
# Filter out intercept and focus on main predictors
investment_coef = investment_regression[~investment_regression['term'].str.contains('Intercept|C\(Year')]
investment_coef = investment_coef.sort_values('estimate', ascending=False)

plt.figure(figsize=(12, 8))
ax = sns.barplot(x='term', y='estimate', data=investment_coef, palette='viridis')
plt.title('Factors Influencing Private Investment (Regression Coefficients)', fontweight='bold')
plt.xlabel('Factor')
plt.ylabel('Coefficient Estimate')
plt.grid(True, alpha=0.3, axis='y')

# Add p-value annotations
for i, row in enumerate(investment_coef.iterrows()):
    index, data = row
    if data['p.value'] < 0.05:
        ax.annotate('*', xy=(i, data['estimate']), ha='center', va='bottom', 
                   color='black', fontsize=20, xytext=(0, 5), 
                   textcoords='offset points')
        
plt.figtext(0.01, 0.01, "* indicates statistical significance (p < 0.05)", ha="left", fontsize=10)
plt.tight_layout()
plt.savefig(os.path.join(output_dir, 'investment_regression_coefficients.png'), dpi=300, bbox_inches='tight')
plt.close()

# 5.3 Regression Results Visualization - Business Continuity Model
# Filter out intercept and focus on main predictors
continuity_coef = continuity_regression[~continuity_regression['term'].str.contains('Intercept|C\(Year')]
continuity_coef = continuity_coef.sort_values('estimate', ascending=False)

plt.figure(figsize=(12, 8))
ax = sns.barplot(x='term', y='estimate', data=continuity_coef, palette='viridis')
plt.title('Factors Influencing Business Continuity (Regression Coefficients)', fontweight='bold')
plt.xlabel('Factor')
plt.ylabel('Coefficient Estimate')
plt.grid(True, alpha=0.3, axis='y')

# Add p-value annotations
for i, row in enumerate(continuity_coef.iterrows()):
    index, data = row
    if data['p.value'] < 0.05:
        ax.annotate('*', xy=(i, data['estimate']), ha='center', va='bottom', 
                   color='black', fontsize=20, xytext=(0, 5), 
                   textcoords='offset points')
        
plt.figtext(0.01, 0.01, "* indicates statistical significance (p < 0.05)", ha="left", fontsize=10)
plt.tight_layout()
plt.savefig(os.path.join(output_dir, 'continuity_regression_coefficients.png'), dpi=300, bbox_inches='tight')
plt.close()

print("All visualizations have been created successfully!")
print(f"Output saved to: {output_dir}")
