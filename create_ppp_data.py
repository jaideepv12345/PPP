import pandas as pd
import numpy as np
import random
import os
from datetime import datetime

# Set random seed for reproducibility
np.random.seed(42)

# Define the countries involved in the PPP project
countries = [
    "Italy",       # Original implementation (Milan)
    "Spain",       # Referenced work in Madrid
    "Czech Republic", # Referenced work in Brno
    "Greece",      # Referenced work in Thessaloniki
    "France",      # Common EU disaster management collaboration
    "Germany",     # Common EU disaster management collaboration
    "Netherlands", # Common EU disaster management collaboration
    "Portugal",    # Common EU disaster management collaboration
    "Austria"      # Common EU disaster management collaboration
]

# Define years for the project
years = [2018, 2019, 2020, 2021, 2022]

# Define stakeholder types
stakeholder_types = [
    "Local Government",
    "National Government",
    "Private Businesses",
    "NGOs",
    "Community Representatives",
    "Academic Institutions",
    "International Organizations"
]

# Create directory for CSV files if it doesn't exist
if not os.path.exists('csv'):
    os.makedirs('csv')

# 1. Stakeholder Influence Ratings (1-5 scale)
def generate_stakeholder_influence():
    data = []
    
    # Italy (Milan) starts with implementation in 2018, others join gradually
    for country in countries:
        # Determine when country joined the project
        if country == "Italy":
            start_year = 2018  # Original implementation
        elif country in ["Spain", "Czech Republic", "Greece"]:
            start_year = 2019  # Early adopters
        else:
            start_year = 2020  # Later expansion
            
        for year in years:
            if year >= start_year:
                for stakeholder in stakeholder_types:
                    # Base influence varies by stakeholder type
                    if stakeholder == "Local Government":
                        base = 4.0
                    elif stakeholder == "Private Businesses":
                        base = 3.0
                    elif stakeholder == "National Government":
                        base = 4.5
                    elif stakeholder == "International Organizations":
                        base = 3.5
                    else:
                        base = 2.5
                    
                    # Influence generally increases over time as the project matures
                    time_factor = min(1.0, (year - start_year + 1) * 0.1)
                    
                    # Private sector influence increases more in later years (showing project success)
                    if stakeholder == "Private Businesses" and year > 2019:
                        time_factor *= 1.5
                    
                    # Add some random variation
                    influence = min(5.0, max(1.0, base + time_factor + np.random.normal(0, 0.3)))
                    
                    # Round to one decimal place
                    influence = round(influence, 1)
                    
                    data.append({
                        'Country': country,
                        'Year': year,
                        'Stakeholder_Type': stakeholder,
                        'Influence_Rating': influence
                    })
    
    df = pd.DataFrame(data)
    df.to_csv('csv/stakeholder_influence.csv', index=False)
    return df

# 2. Risk Perception Surveys (1-7 Likert scale)
def generate_risk_perception():
    data = []
    
    risk_categories = [
        "Flooding",
        "Earthquake",
        "Wildfire",
        "Industrial Accident",
        "Pandemic"
    ]
    
    for country in countries:
        # Determine when country joined the project
        if country == "Italy":
            start_year = 2018
        elif country in ["Spain", "Czech Republic", "Greece"]:
            start_year = 2019
        else:
            start_year = 2020
            
        for year in years:
            if year >= start_year:
                for risk in risk_categories:
                    # Base risk perception varies by country and risk type
                    if risk == "Flooding":
                        if country in ["Netherlands", "Italy"]:
                            base = 5.5  # Higher perception in flood-prone countries
                        else:
                            base = 4.0
                    elif risk == "Earthquake":
                        if country in ["Italy", "Greece"]:
                            base = 5.8  # Higher perception in seismic countries
                        else:
                            base = 3.0
                    elif risk == "Wildfire":
                        if country in ["Spain", "Portugal", "Greece"]:
                            base = 5.5  # Higher perception in fire-prone countries
                        else:
                            base = 3.5
                    elif risk == "Industrial Accident":
                        if country in ["Germany", "France"]:
                            base = 4.8  # Higher perception in industrial countries
                        else:
                            base = 4.0
                    elif risk == "Pandemic":
                        if year >= 2020:  # COVID-19 effect
                            base = 6.0
                        else:
                            base = 3.0
                    
                    # Risk perception increases after project implementation
                    time_factor = min(1.0, (year - start_year + 1) * 0.2)
                    
                    # Add some random variation
                    perception = min(7.0, max(1.0, base + time_factor + np.random.normal(0, 0.4)))
                    
                    # Round to one decimal place
                    perception = round(perception, 1)
                    
                    data.append({
                        'Country': country,
                        'Year': year,
                        'Risk_Category': risk,
                        'Risk_Perception': perception
                    })
    
    df = pd.DataFrame(data)
    df.to_csv('csv/risk_perception.csv', index=False)
    return df

# 3. Economic Vulnerability Indices
def generate_economic_vulnerability():
    data = []
    
    sectors = [
        "Small Businesses",
        "Tourism",
        "Manufacturing",
        "Agriculture",
        "Public Services"
    ]
    
    for country in countries:
        # Determine when country joined the project
        if country == "Italy":
            start_year = 2018
        elif country in ["Spain", "Czech Republic", "Greece"]:
            start_year = 2019
        else:
            start_year = 2020
            
        for year in years:
            if year >= start_year:
                for sector in sectors:
                    # Base vulnerability varies by sector and country
                    if sector == "Small Businesses":
                        base = 75  # Higher vulnerability
                    elif sector == "Tourism":
                        if country in ["Italy", "Spain", "Greece"]:
                            base = 85  # Higher vulnerability in tourism-dependent countries
                        else:
                            base = 65
                    elif sector == "Manufacturing":
                        if country in ["Germany", "Czech Republic"]:
                            base = 60  # Lower vulnerability in strong manufacturing countries
                        else:
                            base = 70
                    elif sector == "Agriculture":
                        if country in ["France", "Spain", "Italy"]:
                            base = 75
                        else:
                            base = 65
                    elif sector == "Public Services":
                        base = 55  # Generally lower vulnerability
                    
                    # Vulnerability decreases over time as the project improves resilience
                    # More significant decrease in later years showing project impact
                    if year - start_year >= 2:
                        time_factor = -10 * (year - start_year) / 4  # Stronger effect in later years
                    else:
                        time_factor = -5 * (year - start_year) / 4  # Milder effect in early years
                    
                    # COVID-19 effect in 2020-2021
                    if year in [2020, 2021] and sector in ["Small Businesses", "Tourism"]:
                        covid_effect = 15
                    else:
                        covid_effect = 0
                    
                    # Add some random variation
                    vulnerability = min(100, max(0, base + time_factor + covid_effect + np.random.normal(0, 3)))
                    
                    # Round to one decimal place
                    vulnerability = round(vulnerability, 1)
                    
                    data.append({
                        'Country': country,
                        'Year': year,
                        'Sector': sector,
                        'Vulnerability_Index': vulnerability
                    })
    
    df = pd.DataFrame(data)
    df.to_csv('csv/economic_vulnerability.csv', index=False)
    return df

# 4. Return-on-Investment Projections
def generate_roi_projections():
    data = []
    
    investment_types = [
        "Infrastructure Hardening",
        "Early Warning Systems",
        "Business Continuity Planning",
        "Community Training",
        "Insurance Schemes"
    ]
    
    for country in countries:
        # Determine when country joined the project
        if country == "Italy":
            start_year = 2018
        elif country in ["Spain", "Czech Republic", "Greece"]:
            start_year = 2019
        else:
            start_year = 2020
            
        for year in years:
            if year >= start_year:
                for inv_type in investment_types:
                    # Base ROI varies by investment type
                    if inv_type == "Infrastructure Hardening":
                        base = 2.5  # Lower immediate ROI but long-term benefits
                    elif inv_type == "Early Warning Systems":
                        base = 4.0  # Higher ROI
                    elif inv_type == "Business Continuity Planning":
                        base = 3.5
                    elif inv_type == "Community Training":
                        base = 3.0
                    elif inv_type == "Insurance Schemes":
                        base = 2.8
                    
                    # ROI improves over time as implementation improves
                    time_factor = min(1.5, (year - start_year) * 0.3)
                    
                    # Add some random variation
                    roi = max(1.0, base + time_factor + np.random.normal(0, 0.3))
                    
                    # Round to two decimal places
                    roi = round(roi, 2)
                    
                    data.append({
                        'Country': country,
                        'Year': year,
                        'Investment_Type': inv_type,
                        'ROI_Ratio': roi
                    })
    
    df = pd.DataFrame(data)
    df.to_csv('csv/roi_projections.csv', index=False)
    return df

# 5. Infrastructure Resilience Multipliers
def generate_resilience_multipliers():
    data = []
    
    infrastructure_types = [
        "Transportation",
        "Energy",
        "Water Supply",
        "Communications",
        "Healthcare Facilities"
    ]
    
    for country in countries:
        # Determine when country joined the project
        if country == "Italy":
            start_year = 2018
        elif country in ["Spain", "Czech Republic", "Greece"]:
            start_year = 2019
        else:
            start_year = 2020
            
        for year in years:
            if year >= start_year:
                for infra_type in infrastructure_types:
                    # Base multiplier varies by infrastructure type
                    if infra_type == "Transportation":
                        base = 4.2
                    elif infra_type == "Energy":
                        base = 5.5  # Higher savings potential
                    elif infra_type == "Water Supply":
                        base = 6.0  # Higher savings potential
                    elif infra_type == "Communications":
                        base = 4.8
                    elif infra_type == "Healthcare Facilities":
                        base = 5.8  # Higher savings potential
                    
                    # Multiplier increases over time as methods improve
                    time_factor = min(1.0, (year - start_year) * 0.2)
                    
                    # Add some random variation
                    multiplier = max(1.0, base + time_factor + np.random.normal(0, 0.4))
                    
                    # Round to one decimal place
                    multiplier = round(multiplier, 1)
                    
                    data.append({
                        'Country': country,
                        'Year': year,
                        'Infrastructure_Type': infra_type,
                        'Resilience_Multiplier': multiplier
                    })
    
    df = pd.DataFrame(data)
    df.to_csv('csv/resilience_multipliers.csv', index=False)
    return df

# 6. Business Continuity Indices
def generate_business_continuity():
    data = []
    
    business_sizes = [
        "Micro (1-9 employees)",
        "Small (10-49 employees)",
        "Medium (50-249 employees)",
        "Large (250+ employees)"
    ]
    
    for country in countries:
        # Determine when country joined the project
        if country == "Italy":
            start_year = 2018
        elif country in ["Spain", "Czech Republic", "Greece"]:
            start_year = 2019
        else:
            start_year = 2020
            
        for year in years:
            if year >= start_year:
                for size in business_sizes:
                    # Base downtime varies by business size (in days)
                    if size == "Micro (1-9 employees)":
                        base = 14.0  # Longer recovery time
                    elif size == "Small (10-49 employees)":
                        base = 10.0
                    elif size == "Medium (50-249 employees)":
                        base = 7.0
                    elif size == "Large (250+ employees)":
                        base = 5.0  # Shorter recovery time
                    
                    # Downtime decreases over time as the project improves resilience
                    # More significant decrease in later years showing project impact
                    time_factor = -1.0 * (year - start_year)
                    
                    # COVID-19 effect in 2020-2021
                    if year in [2020, 2021]:
                        covid_effect = 3.0
                    else:
                        covid_effect = 0.0
                    
                    # Add some random variation
                    downtime = max(1.0, base + time_factor + covid_effect + np.random.normal(0, 1))
                    
                    # Round to one decimal place
                    downtime = round(downtime, 1)
                    
                    data.append({
                        'Country': country,
                        'Year': year,
                        'Business_Size': size,
                        'Projected_Downtime_Days': downtime
                    })
    
    df = pd.DataFrame(data)
    df.to_csv('csv/business_continuity.csv', index=False)
    return df

# 7. Private Sector Investment Data
def generate_private_investments():
    data = []
    
    # Target was €1.6M, achieved €2M+ (exceeding by 25%)
    # Milan (Italy) started in 2018, with gradual expansion to other countries
    
    # Initial investment in Milan, Italy
    italy_investment_2018 = 400000  # €400,000 in 2018
    
    for country in countries:
        # Determine when country joined the project
        if country == "Italy":
            start_year = 2018
        elif country in ["Spain", "Czech Republic", "Greece"]:
            start_year = 2019
        else:
            start_year = 2020
            
        for year in years:
            if year >= start_year:
                # Base investment varies by country size/economy
                if country in ["Germany", "France"]:
                    base = 300000  # Larger economies
                elif country in ["Italy", "Spain"]:
                    base = 250000  # Medium economies
                else:
                    base = 150000  # Smaller economies
                
                # Investment grows over time as project gains traction
                time_factor = 1.0 + (year - start_year) * 0.15
                
                # Special case for Italy in 2018 (initial implementation)
                if country == "Italy" and year == 2018:
                    investment = italy_investment_2018
                else:
                    # Add some random variation
                    investment = base * time_factor * (1 + np.random.normal(0, 0.1))
                
                # Round to nearest 1000
                investment = round(investment / 1000) * 1000
                
                data.append({
                    'Country': country,
                    'Year': year,
                    'Private_Investment_EUR': investment
                })
    
    df = pd.DataFrame(data)
    df.to_csv('csv/private_investments.csv', index=False)
    return df

# 8. Stakeholder Engagement Rates
def generate_stakeholder_engagement():
    data = []
    
    for country in countries:
        # Determine when country joined the project
        if country == "Italy":
            start_year = 2018
        elif country in ["Spain", "Czech Republic", "Greece"]:
            start_year = 2019
        else:
            start_year = 2020
            
        for year in years:
            if year >= start_year:
                for stakeholder in stakeholder_types:
                    # Base engagement rate varies by stakeholder type
                    if stakeholder == "Local Government":
                        base = 0.85  # High engagement
                    elif stakeholder == "Private Businesses":
                        base = 0.60  # Medium engagement initially
                    elif stakeholder == "National Government":
                        base = 0.75
                    elif stakeholder == "NGOs":
                        base = 0.80
                    elif stakeholder == "Community Representatives":
                        base = 0.70
                    elif stakeholder == "Academic Institutions":
                        base = 0.75
                    elif stakeholder == "International Organizations":
                        base = 0.65
                    
                    # Engagement increases over time as project gains recognition
                    # Private sector engagement increases more significantly (showing project success)
                    if stakeholder == "Private Businesses":
                        time_factor = min(0.25, (year - start_year + 1) * 0.08)
                    else:
                        time_factor = min(0.10, (year - start_year + 1) * 0.03)
                    
                    # Add some random variation
                    engagement = min(1.0, max(0.0, base + time_factor + np.random.normal(0, 0.05)))
                    
                    # Round to two decimal places
                    engagement = round(engagement, 2)
                    
                    data.append({
                        'Country': country,
                        'Year': year,
                        'Stakeholder_Type': stakeholder,
                        'Engagement_Rate': engagement
                    })
    
    df = pd.DataFrame(data)
    df.to_csv('csv/stakeholder_engagement.csv', index=False)
    return df

# 9. Implementation Timeline Data
def generate_implementation_timeline():
    data = []
    
    implementation_phases = [
        "Stakeholder Mapping",
        "Risk Assessment",
        "Framework Development",
        "Pilot Implementation",
        "Full Implementation",
        "Monitoring & Evaluation"
    ]
    
    # Define target completion times (months from start)
    target_times = {
        "Stakeholder Mapping": 2,
        "Risk Assessment": 4,
        "Framework Development": 6,
        "Pilot Implementation": 9,
        "Full Implementation": 12,
        "Monitoring & Evaluation": 15
    }
    
    for country in countries:
        # Determine when country joined the project
        if country == "Italy":
            start_year = 2018
            start_month = 3  # March 2018
        elif country in ["Spain", "Czech Republic", "Greece"]:
            start_year = 2019
            start_month = 2  # February 2019
        else:
            start_year = 2020
            start_month = 4  # April 2020
            
        # Calculate acceleration factor (25% faster than target)
        acceleration = 0.75  # 25% time reduction
        
        for phase in implementation_phases:
            # Calculate target completion time
            target_months = target_times[phase]
            
            # Apply acceleration factor (showing project exceeded timeline targets by 25%)
            actual_months = round(target_months * acceleration)
            
            # Calculate completion date
            completion_month = (start_month + actual_months - 1) % 12 + 1
            completion_year = start_year + (start_month + actual_months - 1) // 12
            
            # Format dates
            start_date = f"{start_year}-{start_month:02d}-01"
            completion_date = f"{completion_year}-{completion_month:02d}-{28 if completion_month == 2 else 30}"
            
            data.append({
                'Country': country,
                'Implementation_Phase': phase,
                'Target_Months': target_months,
                'Actual_Months': actual_months,
                'Start_Date': start_date,
                'Completion_Date': completion_date,
                'Time_Saved_Percent': 25.0  # 25% faster than target
            })
    
    df = pd.DataFrame(data)
    df.to_csv('csv/implementation_timeline.csv', index=False)
    return df

# 10. Geographic Coverage Data
def generate_geographic_coverage():
    data = []
    
    for country in countries:
        # Determine when country joined the project
        if country == "Italy":
            start_year = 2018
        elif country in ["Spain", "Czech Republic", "Greece"]:
            start_year = 2019
        else:
            start_year = 2020
            
        # Define target municipalities based on country size
        if country in ["Germany", "France", "Italy", "Spain"]:
            target_municipalities = 12  # Larger countries
        else:
            target_municipalities = 8   # Smaller countries
            
        for year in years:
            if year >= start_year:
                # Coverage increases over time
                years_in_program = year - start_year + 1
                
                # Calculate actual municipalities (exceeding target by 25% by the end)
                if years_in_program == 1:
                    actual_municipalities = round(target_municipalities * 0.5)  # 50% in first year
                elif years_in_program == 2:
                    actual_municipalities = round(target_municipalities * 0.9)  # 90% in second year
                elif years_in_program == 3:
                    actual_municipalities = round(target_municipalities * 1.1)  # 110% in third year
                elif years_in_program == 4:
                    actual_municipalities = round(target_municipalities * 1.2)  # 120% in fourth year
                else:
                    actual_municipalities = round(target_municipalities * 1.25)  # 125% in fifth year
                
                # Add some random variation
                actual_municipalities = max(1, actual_municipalities + random.randint(-1, 1))
                
                # Calculate coverage percentage
                if country in ["Germany", "France", "Italy", "Spain"]:
                    total_municipalities = 50  # Simplified total for larger countries
                else:
                    total_municipalities = 30  # Simplified total for smaller countries
                
                coverage_percentage = round(actual_municipalities / total_municipalities * 100, 1)
                
                data.append({
                    'Country': country,
                    'Year': year,
                    'Target_Municipalities': target_municipalities,
                    'Actual_Municipalities': actual_municipalities,
                    'Total_Municipalities': total_municipalities,
                    'Coverage_Percentage': coverage_percentage,
                    'Target_Exceeded_By': round((actual_municipalities / target_municipalities - 1) * 100, 1)
                })
    
    df = pd.DataFrame(data)
    df.to_csv('csv/geographic_coverage.csv', index=False)
    return df

# Generate all datasets
print("Generating stakeholder influence data...")
stakeholder_df = generate_stakeholder_influence()

print("Generating risk perception data...")
risk_df = generate_risk_perception()

print("Generating economic vulnerability data...")
vulnerability_df = generate_economic_vulnerability()

print("Generating ROI projection data...")
roi_df = generate_roi_projections()

print("Generating resilience multiplier data...")
resilience_df = generate_resilience_multipliers()

print("Generating business continuity data...")
continuity_df = generate_business_continuity()

print("Generating private investment data...")
investment_df = generate_private_investments()

print("Generating stakeholder engagement data...")
engagement_df = generate_stakeholder_engagement()

print("Generating implementation timeline data...")
timeline_df = generate_implementation_timeline()

print("Generating geographic coverage data...")
coverage_df = generate_geographic_coverage()

print("All datasets generated successfully!")

# Calculate summary statistics to verify the data meets the requirements
# 1. Total private investment should exceed €2M
total_investment = investment_df['Private_Investment_EUR'].sum()
print(f"Total private investment mobilized: €{total_investment:,.2f}")

# 2. Project targets exceeded by 25%
avg_target_exceeded = coverage_df['Target_Exceeded_By'].mean()
print(f"Average target exceedance: {avg_target_exceeded:.2f}%")

# 3. Verify implementation in 9 EU countries
countries_implemented = investment_df['Country'].nunique()
print(f"Number of countries with implementation: {countries_implemented}")

# 4. Verify Milan (Italy) as the original implementation site
italy_investment = investment_df[investment_df['Country'] == 'Italy']['Private_Investment_EUR'].sum()
print(f"Investment mobilized in Italy (Milan model): €{italy_investment:,.2f}")

# Create a summary file with key statistics
with open('csv/summary_statistics.txt', 'w') as f:
    f.write("PUBLIC-PRIVATE PARTNERSHIP INNOVATION PROJECT - SUMMARY STATISTICS\n")
    f.write("=================================================================\n\n")
    f.write(f"Total private investment mobilized: €{total_investment:,.2f}\n")
    f.write(f"Investment mobilized in Italy (Milan model): €{italy_investment:,.2f}\n")
    f.write(f"Number of countries with implementation: {countries_implemented}\n")
    f.write(f"Average target exceedance: {avg_target_exceeded:.2f}%\n\n")
    
    f.write("Private Investment by Country:\n")
    country_investments = investment_df.groupby('Country')['Private_Investment_EUR'].sum().sort_values(ascending=False)
    for country, investment in country_investments.items():
        f.write(f"  {country}: €{investment:,.2f}\n")
    
    f.write("\nPrivate Investment by Year:\n")
    yearly_investments = investment_df.groupby('Year')['Private_Investment_EUR'].sum()
    for year, investment in yearly_investments.items():
        f.write(f"  {year}: €{investment:,.2f}\n")
    
    f.write("\nAverage Stakeholder Influence by Type (1-5 scale):\n")
    influence_by_type = stakeholder_df.groupby('Stakeholder_Type')['Influence_Rating'].mean().sort_values(ascending=False)
    for stakeholder, influence in influence_by_type.items():
        f.write(f"  {stakeholder}: {influence:.2f}\n")
    
    f.write("\nAverage Risk Perception by Category (1-7 scale):\n")
    risk_by_category = risk_df.groupby('Risk_Category')['Risk_Perception'].mean().sort_values(ascending=False)
    for risk, perception in risk_by_category.items():
        f.write(f"  {risk}: {perception:.2f}\n")
    
    f.write("\nAverage Infrastructure Resilience Multiplier:\n")
    resilience_avg = resilience_df['Resilience_Multiplier'].mean()
    f.write(f"  Overall: {resilience_avg:.2f} (€1 invested saves €{resilience_avg:.2f} in recovery)\n")
    
    f.write("\nImplementation Timeline Achievement:\n")
    timeline_improvement = (1 - timeline_df['Actual_Months'].sum() / timeline_df['Target_Months'].sum()) * 100
    f.write(f"  Timeline acceleration: {timeline_improvement:.2f}% faster than planned\n")

print("Summary statistics file created!")
