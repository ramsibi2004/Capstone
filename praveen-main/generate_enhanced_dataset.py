"""
Enhanced Animal Disease Dataset Preparation
Generates comprehensive, clean, and balanced dataset for disease prediction
"""

import pandas as pd
import numpy as np
import os
import warnings
from datetime import datetime, timedelta

warnings.filterwarnings('ignore')

# Enhanced disease specifications
DISEASE_SPECS = {
    'Mange': {
        'animals': ['Dog', 'Cat', 'Cattle', 'Sheep', 'Goat'],
        'primary_symptoms': ['itching', 'hair_loss', 'scabbing', 'skin_irritation'],
        'secondary_symptoms': ['inflammation', 'odor', 'redness', 'crusty_skin'],
        'severity': 'High',
        'contagious': True,
        'occurrence_rate': 0.15,
    },
    'Ringworm': {
        'animals': ['Dog', 'Cat', 'Cattle', 'Rabbit', 'Hamster'],
        'primary_symptoms': ['circular_lesion', 'hair_loss', 'scaling', 'brown_patches'],
        'secondary_symptoms': ['itching', 'redness', 'broken_hair', 'dandruff'],
        'severity': 'Medium',
        'contagious': True,
        'occurrence_rate': 0.12,
    },
    'Skin Infection': {
        'animals': ['Dog', 'Cat', 'Cattle', 'Pig', 'Sheep'],
        'primary_symptoms': ['redness', 'pustules', 'discharge', 'swelling'],
        'secondary_symptoms': ['odor', 'crusting', 'hair_loss', 'pain'],
        'severity': 'High',
        'contagious': True,
        'occurrence_rate': 0.18,
    },
    'Fungal Infection': {
        'animals': ['Dog', 'Cat', 'Rabbit', 'Hamster', 'Bird'],
        'primary_symptoms': ['dry_patches', 'scaling', 'discoloration', 'hair_loss'],
        'secondary_symptoms': ['dandruff', 'itching', 'dull_coat', 'thickened_skin'],
        'severity': 'Medium',
        'contagious': False,
        'occurrence_rate': 0.10,
    },
    'Eczema': {
        'animals': ['Dog', 'Cat', 'Rabbit', 'Hamster'],
        'primary_symptoms': ['itching', 'dry_skin', 'redness', 'inflammation'],
        'secondary_symptoms': ['scratching', 'hair_loss', 'thickened_skin', 'scaling'],
        'severity': 'Medium',
        'contagious': False,
        'occurrence_rate': 0.14,
    },
    'Mite Infestation': {
        'animals': ['Dog', 'Cat', 'Rabbit', 'Hamster', 'Bird'],
        'primary_symptoms': ['intense_itching', 'hair_loss', 'scabbing', 'burrows'],
        'secondary_symptoms': ['inflammation', 'skin_damage', 'infection', 'crusting'],
        'severity': 'High',
        'contagious': True,
        'occurrence_rate': 0.16,
    },
    'Allergic Dermatitis': {
        'animals': ['Dog', 'Cat', 'Rabbit', 'Hamster'],
        'primary_symptoms': ['itching', 'redness', 'swelling', 'skin_irritation'],
        'secondary_symptoms': ['scratching', 'hair_loss', 'hot_spots', 'inflammation'],
        'severity': 'Medium',
        'contagious': False,
        'occurrence_rate': 0.09,
    },
    'Bacterial Infection': {
        'animals': ['Dog', 'Cat', 'Cattle', 'Pig', 'Sheep'],
        'primary_symptoms': ['pustules', 'discharge', 'redness', 'swelling'],
        'secondary_symptoms': ['crusting', 'hair_loss', 'pain', 'odor'],
        'severity': 'High',
        'contagious': True,
        'occurrence_rate': 0.20,
    },
    'Dry Skin': {
        'animals': ['Dog', 'Cat', 'Rabbit', 'Hamster'],
        'primary_symptoms': ['scaling', 'dry_patches', 'dandruff', 'dull_coat'],
        'secondary_symptoms': ['itching', 'flaking', 'roughness', 'irritation'],
        'severity': 'Low',
        'contagious': False,
        'occurrence_rate': 0.08,
    },
}

def generate_enhanced_dataset(num_records=5000, output_file='Animal_Disease_dataset_Enhanced.csv'):
    """
    Generate comprehensive disease dataset with balanced records
    """
    
    print(f"\n{'='*60}")
    print("ENHANCED ANIMAL DISEASE DATASET GENERATION")
    print(f"{'='*60}\n")
    
    records = []
    total_occurrences = sum(spec['occurrence_rate'] for spec in DISEASE_SPECS.values())
    
    diseases = list(DISEASE_SPECS.keys())
    print(f"Diseases: {len(diseases)}")
    print(f"Target records: {num_records}\n")
    
    for disease_name, disease_spec in DISEASE_SPECS.items():
        # Calculate number of records for this disease
        disease_records = int(num_records * (disease_spec['occurrence_rate'] / total_occurrences))
        
        print(f"Generating {disease_records} records for {disease_name}...")
        
        for i in range(disease_records):
            # Select random animal
            animal = np.random.choice(disease_spec['animals'])
            
            # Combine primary and secondary symptoms
            all_symptoms = disease_spec['primary_symptoms'] + disease_spec['secondary_symptoms']
            
            # Select 5 symptoms (with emphasis on primary)
            primary_count = np.random.randint(2, 4)
            primary = np.random.choice(disease_spec['primary_symptoms'], size=primary_count, replace=False)
            secondary = np.random.choice(disease_spec['secondary_symptoms'], size=5-primary_count, replace=False)
            
            symptoms = list(primary) + list(secondary)
            np.random.shuffle(symptoms)
            
            # Create record
            record = {
                'AnimalName': animal,
                'Disease': disease_name,
                'symptoms1': symptoms[0],
                'symptoms2': symptoms[1],
                'symptoms3': symptoms[2],
                'symptoms4': symptoms[3],
                'symptoms5': symptoms[4],
                'Dangerous': 'Yes' if disease_spec['severity'] in ['High', 'Critical'] else 'No',
                'Contagious': 'Yes' if disease_spec['contagious'] else 'No',
                'Severity': disease_spec['severity'],
                'RecordDate': (datetime.now() - timedelta(days=np.random.randint(0, 365))).strftime('%Y-%m-%d'),
            }
            
            records.append(record)
            
            if (i + 1) % 500 == 0:
                print(f"  [OK] Generated {i + 1}/{disease_records}")
        
        print(f"  [OK] Completed {disease_name}\n")
    
    # Create DataFrame
    df = pd.DataFrame(records)
    
    # Shuffle records
    df = df.sample(frac=1).reset_index(drop=True)
    
    # Save to CSV
    df.to_csv(output_file, index=False)
    
    print(f"\n{'='*60}")
    print(f"Dataset Generation Complete!")
    print(f"{'='*60}")
    print(f"Total Records: {len(df)}")
    print(f"Diseases: {df['Disease'].nunique()}")
    print(f"Animals: {df['AnimalName'].nunique()}")
    print(f"\nDisease Distribution:")
    print(df['Disease'].value_counts())
    print(f"\nAnimal Distribution:")
    print(df['AnimalName'].value_counts())
    print(f"\nSeverity Distribution:")
    print(df['Severity'].value_counts())
    print(f"\nFile saved: {output_file}")
    print(f"{'='*60}\n")
    
    return df


def verify_dataset(csv_file='Animal_Disease_dataset_Enhanced.csv'):
    """Verify dataset quality and completeness"""
    
    print(f"\n{'='*60}")
    print("DATASET VERIFICATION")
    print(f"{'='*60}\n")
    
    df = pd.read_csv(csv_file)
    
    # Check for missing values
    print("Missing Values:")
    missing = df.isnull().sum()
    if missing.sum() == 0:
        print("  [OK] No missing values found")
    else:
        print(missing[missing > 0])
    
    # Check for duplicates
    print(f"\nDuplicate Records: {df.duplicated().sum()}")
    
    # Check symbol integrity
    print(f"\nColumn Check:")
    required_cols = ['AnimalName', 'Disease', 'symptoms1', 'symptoms2', 'symptoms3', 
                     'symptoms4', 'symptoms5', 'Dangerous', 'Contagious', 'Severity']
    for col in required_cols:
        if col in df.columns:
            print(f"  [OK] {col}: {df[col].nunique()} unique values")
        else:
            print(f"  [ERROR] {col}: MISSING")
    
    # Class balance check
    print(f"\nClass Balance:")
    class_counts = df['Disease'].value_counts()
    for disease, count in class_counts.items():
        percentage = (count / len(df)) * 100
        print(f"  {disease}: {count} ({percentage:.1f}%)")
    
    print(f"\n{'='*60}\n")
    
    return df


if __name__ == '__main__':
    # Generate enhanced dataset
    df = generate_enhanced_dataset(num_records=5000)
    
    # Verify dataset
    df_verified = verify_dataset()
