import pandas as pd
import numpy as np
from pathlib import Path

# Set display options
pd.set_option('display.max_columns', None)
pd.set_option('display.width', 200)
pd.set_option('display.max_colwidth', 50)

# File paths
data_dir = Path(r'D:\MIAMI CITY\Code red  ICU healthcare analytics\data\cleaned')
patients_file = data_dir / 'patients_cleaned.csv'
conditions_file = data_dir / 'conditions_cleaned.csv'
encounters_file = data_dir / 'encounters_cleaned.csv'
output_file = Path(r'D:\MIAMI CITY\Code red  ICU healthcare analytics\analysis_report.txt')

# Open output file
with open(output_file, 'w', encoding='utf-8') as f:
    f.write("="*100 + "\n")
    f.write("ICU HEALTHCARE ANALYTICS - COMPREHENSIVE DATA ANALYSIS\n")
    f.write("="*100 + "\n")

    # ==================== PATIENTS ANALYSIS ====================
    f.write("\n" + "="*100 + "\n")
    f.write("1. PATIENTS DATA ANALYSIS\n")
    f.write("="*100 + "\n")

    patients_df = pd.read_csv(patients_file)
    f.write(f"\n📊 Dataset Shape: {patients_df.shape[0]:,} rows × {patients_df.shape[1]} columns\n")
    f.write(f"\n📋 Column Names:\n")
    for i, col in enumerate(patients_df.columns, 1):
        f.write(f"  {i}. {col} ({patients_df[col].dtype})\n")

    f.write(f"\n🔍 Sample Data (First 3 Rows):\n")
    f.write(patients_df.head(3).to_string() + "\n")

    f.write(f"\n❌ Missing Values:\n")
    missing = patients_df.isnull().sum()
    missing_pct = (missing / len(patients_df) * 100).round(2)
    missing_df = pd.DataFrame({'Missing Count': missing, 'Percentage': missing_pct})
    if missing_df[missing_df['Missing Count'] > 0].empty:
        f.write("  No missing values found!\n")
    else:
        f.write(missing_df[missing_df['Missing Count'] > 0].to_string() + "\n")

    f.write(f"\n📈 Numerical Statistics:\n")
    f.write(patients_df.describe().to_string() + "\n")

    # ==================== CONDITIONS ANALYSIS ====================
    f.write("\n" + "="*100 + "\n")
    f.write("2. CONDITIONS DATA ANALYSIS\n")
    f.write("="*100 + "\n")

    conditions_df = pd.read_csv(conditions_file)
    f.write(f"\n📊 Dataset Shape: {conditions_df.shape[0]:,} rows × {conditions_df.shape[1]} columns\n")
    f.write(f"\n📋 Column Names:\n")
    for i, col in enumerate(conditions_df.columns, 1):
        f.write(f"  {i}. {col} ({conditions_df[col].dtype})\n")

    f.write(f"\n🔍 Sample Data (First 3 Rows):\n")
    f.write(conditions_df.head(3).to_string() + "\n")

    f.write(f"\n❌ Missing Values:\n")
    missing = conditions_df.isnull().sum()
    missing_pct = (missing / len(conditions_df) * 100).round(2)
    missing_df = pd.DataFrame({'Missing Count': missing, 'Percentage': missing_pct})
    if missing_df[missing_df['Missing Count'] > 0].empty:
        f.write("  No missing values found!\n")
    else:
        f.write(missing_df[missing_df['Missing Count'] > 0].to_string() + "\n")

    # Top conditions
    if 'DESCRIPTION' in conditions_df.columns:
        f.write(f"\n🏥 Top 15 Most Common Conditions:\n")
        top_conditions = conditions_df['DESCRIPTION'].value_counts().head(15)
        for i, (condition, count) in enumerate(top_conditions.items(), 1):
            f.write(f"  {i}. {condition}: {count:,} cases\n")

    # ==================== ENCOUNTERS ANALYSIS ====================
    f.write("\n" + "="*100 + "\n")
    f.write("3. ENCOUNTERS DATA ANALYSIS\n")
    f.write("="*100 + "\n")

    encounters_df = pd.read_csv(encounters_file)
    f.write(f"\n📊 Dataset Shape: {encounters_df.shape[0]:,} rows × {encounters_df.shape[1]} columns\n")
    f.write(f"\n📋 Column Names:\n")
    for i, col in enumerate(encounters_df.columns, 1):
        f.write(f"  {i}. {col} ({encounters_df[col].dtype})\n")

    f.write(f"\n🔍 Sample Data (First 3 Rows):\n")
    f.write(encounters_df.head(3).to_string() + "\n")

    f.write(f"\n❌ Missing Values:\n")
    missing = encounters_df.isnull().sum()
    missing_pct = (missing / len(encounters_df) * 100).round(2)
    missing_df = pd.DataFrame({'Missing Count': missing, 'Percentage': missing_pct})
    if missing_df[missing_df['Missing Count'] > 0].empty:
        f.write("  No missing values found!\n")
    else:
        f.write(missing_df[missing_df['Missing Count'] > 0].to_string() + "\n")

    # Encounter types
    if 'ENCOUNTERCLASS' in encounters_df.columns:
        f.write(f"\n🏥 Encounter Types Distribution:\n")
        enc_types = encounters_df['ENCOUNTERCLASS'].value_counts()
        for enc_type, count in enc_types.items():
            pct = (count / len(encounters_df) * 100)
            f.write(f"  • {enc_type}: {count:,} ({pct:.2f}%)\n")

    # Cost analysis
    if 'TOTAL_CLAIM_COST' in encounters_df.columns:
        f.write(f"\n💰 Cost Analysis:\n")
        f.write(f"  • Total Healthcare Costs: ${encounters_df['TOTAL_CLAIM_COST'].sum():,.2f}\n")
        f.write(f"  • Average Cost per Encounter: ${encounters_df['TOTAL_CLAIM_COST'].mean():,.2f}\n")
        f.write(f"  • Median Cost per Encounter: ${encounters_df['TOTAL_CLAIM_COST'].median():,.2f}\n")
        f.write(f"  • Max Cost: ${encounters_df['TOTAL_CLAIM_COST'].max():,.2f}\n")
        f.write(f"  • Min Cost: ${encounters_df['TOTAL_CLAIM_COST'].min():,.2f}\n")

    # ==================== CROSS-DATASET INSIGHTS ====================
    f.write("\n" + "="*100 + "\n")
    f.write("4. CROSS-DATASET INSIGHTS & KEY METRICS\n")
    f.write("="*100 + "\n")

    f.write(f"\n📊 OVERALL STATISTICS:\n")
    f.write(f"  • Total Unique Patients: {patients_df.shape[0]:,}\n")
    f.write(f"  • Total Conditions Recorded: {conditions_df.shape[0]:,}\n")
    f.write(f"  • Total Healthcare Encounters: {encounters_df.shape[0]:,}\n")

    if 'Id' in patients_df.columns and 'PATIENT' in encounters_df.columns:
        unique_patients_with_encounters = encounters_df['PATIENT'].nunique()
        f.write(f"\n👥 PATIENT ENGAGEMENT:\n")
        f.write(f"  • Patients with Encounters: {unique_patients_with_encounters:,}\n")
        f.write(f"  • Average Encounters per Patient: {encounters_df.shape[0] / unique_patients_with_encounters:.2f}\n")

    if 'PATIENT' in conditions_df.columns:
        unique_patients_with_conditions = conditions_df['PATIENT'].nunique()
        f.write(f"  • Patients with Conditions: {unique_patients_with_conditions:,}\n")
        f.write(f"  • Average Conditions per Patient: {conditions_df.shape[0] / unique_patients_with_conditions:.2f}\n")

    # Demographics
    if 'GENDER' in patients_df.columns:
        f.write(f"\n👤 DEMOGRAPHICS:\n")
        gender_dist = patients_df['GENDER'].value_counts()
        for gender, count in gender_dist.items():
            pct = (count / len(patients_df) * 100)
            f.write(f"  • {gender}: {count:,} ({pct:.2f}%)\n")

    if 'RACE' in patients_df.columns:
        f.write(f"\n🌍 RACE DISTRIBUTION:\n")
        race_dist = patients_df['RACE'].value_counts().head(10)
        for race, count in race_dist.items():
            pct = (count / len(patients_df) * 100)
            f.write(f"  • {race}: {count:,} ({pct:.2f}%)\n")

    f.write("\n" + "="*100 + "\n")
    f.write("ANALYSIS COMPLETE\n")
    f.write("="*100 + "\n")

print("✅ Analysis complete! Report saved to: analysis_report.txt")
print("\nGenerating summary for console...")

# Print summary to console
print("\n" + "="*80)
print("📊 ICU HEALTHCARE ANALYTICS - QUICK SUMMARY")
print("="*80)
print(f"\n✓ Patients Dataset: {patients_df.shape[0]:,} patients")
print(f"✓ Conditions Dataset: {conditions_df.shape[0]:,} condition records")
print(f"✓ Encounters Dataset: {encounters_df.shape[0]:,} encounters")
print(f"\n📄 Full detailed report available in: analysis_report.txt")
