import pandas as pd
import numpy as np
from pathlib import Path
from datetime import datetime

# File paths
data_dir = Path(r'D:\MIAMI CITY\Code red  ICU healthcare analytics\data\cleaned')
patients_file = data_dir / 'patients_cleaned.csv'
conditions_file = data_dir / 'conditions_cleaned.csv'
encounters_file = data_dir / 'encounters_cleaned.csv'

# Load data
print("Loading datasets...")
patients_df = pd.read_csv(patients_file)
conditions_df = pd.read_csv(conditions_file)
encounters_df = pd.read_csv(encounters_file)

print("\n" + "="*100)
print("🏥 ICU HEALTHCARE ANALYTICS - DETAILED INSIGHTS")
print("="*100)

# ==================== KEY METRICS ====================
print("\n📊 KEY METRICS SUMMARY")
print("-" * 100)
print(f"Total Patients: {patients_df.shape[0]:,}")
print(f"Total Conditions: {conditions_df.shape[0]:,}")
print(f"Total Encounters: {encounters_df.shape[0]:,}")
print(f"Average Conditions per Patient: {conditions_df.shape[0] / patients_df.shape[0]:.2f}")
print(f"Average Encounters per Patient: {encounters_df.shape[0] / patients_df.shape[0]:.2f}")

# ==================== PATIENT DEMOGRAPHICS ====================
print("\n\n👥 PATIENT DEMOGRAPHICS")
print("-" * 100)

# Gender distribution
if 'gender' in patients_df.columns:
    print("\n🚻 Gender Distribution:")
    gender_counts = patients_df['gender'].value_counts()
    for gender, count in gender_counts.items():
        pct = (count / len(patients_df) * 100)
        print(f"  {gender}: {count:,} ({pct:.1f}%)")

# Race distribution
if 'race' in patients_df.columns:
    print("\n🌍 Race Distribution:")
    race_counts = patients_df['race'].value_counts()
    for race, count in race_counts.items():
        pct = (count / len(patients_df) * 100)
        print(f"  {race}: {count:,} ({pct:.1f}%)")

# Ethnicity distribution
if 'ethnicity' in patients_df.columns:
    print("\n🌎 Ethnicity Distribution:")
    ethnicity_counts = patients_df['ethnicity'].value_counts()
    for ethnicity, count in ethnicity_counts.items():
        pct = (count / len(ethnicity_counts) * 100)
        print(f"  {ethnicity}: {count:,} ({pct:.1f}%)")

# Marital status
if 'marital' in patients_df.columns:
    print("\n💍 Marital Status:")
    marital_counts = patients_df['marital'].value_counts()
    for status, count in marital_counts.items():
        pct = (count / patients_df['marital'].notna().sum() * 100)
        print(f"  {status}: {count:,} ({pct:.1f}%)")

# Geographic distribution
if 'county' in patients_df.columns:
    print("\n📍 Top 10 Counties:")
    county_counts = patients_df['county'].value_counts().head(10)
    for i, (county, count) in enumerate(county_counts.items(), 1):
        pct = (count / len(patients_df) * 100)
        print(f"  {i}. {county}: {count:,} ({pct:.1f}%)")

# ==================== FINANCIAL ANALYSIS ====================
print("\n\n💰 FINANCIAL ANALYSIS")
print("-" * 100)

if 'healthcare_expenses' in patients_df.columns:
    print("\n💵 Healthcare Expenses:")
    print(f"  Total Expenses: ${patients_df['healthcare_expenses'].sum():,.2f}")
    print(f"  Average per Patient: ${patients_df['healthcare_expenses'].mean():,.2f}")
    print(f"  Median per Patient: ${patients_df['healthcare_expenses'].median():,.2f}")
    print(f"  Min Expense: ${patients_df['healthcare_expenses'].min():,.2f}")
    print(f"  Max Expense: ${patients_df['healthcare_expenses'].max():,.2f}")

if 'healthcare_coverage' in patients_df.columns:
    print("\n🏥 Healthcare Coverage:")
    print(f"  Total Coverage: ${patients_df['healthcare_coverage'].sum():,.2f}")
    print(f"  Average per Patient: ${patients_df['healthcare_coverage'].mean():,.2f}")
    print(f"  Median per Patient: ${patients_df['healthcare_coverage'].median():,.2f}")
    
if 'income' in patients_df.columns:
    print("\n💼 Patient Income:")
    print(f"  Average Income: ${patients_df['income'].mean():,.2f}")
    print(f"  Median Income: ${patients_df['income'].median():,.2f}")
    print(f"  Min Income: ${patients_df['income'].min():,.2f}")
    print(f"  Max Income: ${patients_df['income'].max():,.2f}")

# Encounter costs
if 'total_claim_cost' in encounters_df.columns:
    print("\n💳 Encounter Costs:")
    print(f"  Total Claims: ${encounters_df['total_claim_cost'].sum():,.2f}")
    print(f"  Average per Encounter: ${encounters_df['total_claim_cost'].mean():,.2f}")
    print(f"  Median per Encounter: ${encounters_df['total_claim_cost'].median():,.2f}")
    print(f"  Max Single Claim: ${encounters_df['total_claim_cost'].max():,.2f}")

if 'payer_coverage' in encounters_df.columns:
    print("\n🏦 Payer Coverage:")
    print(f"  Total Coverage: ${encounters_df['payer_coverage'].sum():,.2f}")
    print(f"  Average per Encounter: ${encounters_df['payer_coverage'].mean():,.2f}")
    
    # Calculate out-of-pocket
    if 'total_claim_cost' in encounters_df.columns:
        out_of_pocket = encounters_df['total_claim_cost'] - encounters_df['payer_coverage']
        print(f"  Total Out-of-Pocket: ${out_of_pocket.sum():,.2f}")
        print(f"  Average Out-of-Pocket: ${out_of_pocket.mean():,.2f}")

# ==================== CONDITION ANALYSIS ====================
print("\n\n🏥 CONDITION ANALYSIS")
print("-" * 100)

if 'description' in conditions_df.columns:
    print("\n🔝 Top 20 Most Common Conditions:")
    top_conditions = conditions_df['description'].value_counts().head(20)
    for i, (condition, count) in enumerate(top_conditions.items(), 1):
        pct = (count / len(conditions_df) * 100)
        print(f"  {i:2d}. {condition[:60]:<60} {count:>5,} ({pct:>5.2f}%)")

# ==================== ENCOUNTER ANALYSIS ====================
print("\n\n🏥 ENCOUNTER ANALYSIS")
print("-" * 100)

if 'encounterclass' in encounters_df.columns:
    print("\n📋 Encounter Types:")
    encounter_types = encounters_df['encounterclass'].value_counts()
    for enc_type, count in encounter_types.items():
        pct = (count / len(encounters_df) * 100)
        print(f"  {enc_type:<20} {count:>6,} ({pct:>5.2f}%)")

if 'description' in encounters_df.columns:
    print("\n🔝 Top 15 Encounter Descriptions:")
    top_encounters = encounters_df['description'].value_counts().head(15)
    for i, (desc, count) in enumerate(top_encounters.items(), 1):
        pct = (count / len(encounters_df) * 100)
        print(f"  {i:2d}. {desc[:60]:<60} {count:>5,} ({pct:>5.2f}%)")

# Reason for encounter
if 'reasondescription' in encounters_df.columns:
    print("\n🔍 Top 10 Reasons for Encounters:")
    reasons = encounters_df['reasondescription'].value_counts().head(10)
    for i, (reason, count) in enumerate(reasons.items(), 1):
        pct = (count / encounters_df['reasondescription'].notna().sum() * 100)
        print(f"  {i:2d}. {reason[:60]:<60} {count:>5,} ({pct:>5.2f}%)")

# ==================== DATA QUALITY ====================
print("\n\n✅ DATA QUALITY ASSESSMENT")
print("-" * 100)

print("\n📊 Patients Dataset:")
print(f"  Total Records: {len(patients_df):,}")
print(f"  Duplicate IDs: {patients_df['id'].duplicated().sum()}")
print(f"  Missing Values: {patients_df.isnull().sum().sum():,}")
print(f"  Completeness: {((1 - patients_df.isnull().sum().sum() / (len(patients_df) * len(patients_df.columns))) * 100):.2f}%")

print("\n📊 Conditions Dataset:")
print(f"  Total Records: {len(conditions_df):,}")
print(f"  Missing Values: {conditions_df.isnull().sum().sum():,}")
print(f"  Completeness: {((1 - conditions_df.isnull().sum().sum() / (len(conditions_df) * len(conditions_df.columns))) * 100):.2f}%")

print("\n📊 Encounters Dataset:")
print(f"  Total Records: {len(encounters_df):,}")
print(f"  Duplicate IDs: {encounters_df['id'].duplicated().sum()}")
print(f"  Missing Values: {encounters_df.isnull().sum().sum():,}")
print(f"  Completeness: {((1 - encounters_df.isnull().sum().sum() / (len(encounters_df) * len(encounters_df.columns))) * 100):.2f}%")

# ==================== MORTALITY ANALYSIS ====================
print("\n\n⚰️ MORTALITY ANALYSIS")
print("-" * 100)

if 'deathdate' in patients_df.columns:
    deceased_count = patients_df['deathdate'].notna().sum()
    alive_count = patients_df['deathdate'].isna().sum()
    mortality_rate = (deceased_count / len(patients_df) * 100)
    
    print(f"\n📊 Mortality Statistics:")
    print(f"  Deceased Patients: {deceased_count:,} ({mortality_rate:.2f}%)")
    print(f"  Living Patients: {alive_count:,} ({100-mortality_rate:.2f}%)")

print("\n" + "="*100)
print("✅ ANALYSIS COMPLETE")
print("="*100)
