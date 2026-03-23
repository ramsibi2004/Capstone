#!/usr/bin/env python3
"""
Integrate Outbreak_240817.csv into Animal_Disease_dataset.csv
Maps outbreak disease data to animal disease format with symptom generation
"""

import pandas as pd
import numpy as np
from datetime import datetime

# Species to Animal Name mapping
SPECIES_MAPPING = {
    'cattle': 'Cattle',
    'cow': 'Cattle',
    'buffalo': 'Buffaloes',
    'swine': 'Pig',
    'pig': 'Pig',
    'poultry': 'Poultry',
    'chicken': 'Poultry',
    'goose': 'Goose',
    'duck': 'Duck',
    'bird': 'Bird',
    'equidae': 'Horse',
    'horse': 'Horse',
    'sheep': 'Sheep',
    'goat': 'Goat',
    'wild boar': 'Boar',
    'swan': 'Swan',
    'mute swan': 'Swan',
}

# Disease-specific symptom patterns
DISEASE_SYMPTOMS = {
    'Influenza - Avian': ['Fever', 'Lethargy', 'Loss of appetite', 'Respiratory distress', 'Ruffled feathers'],
    'African swine fever': ['Fever', 'Loss of appetite', 'Lethargy', 'Skin redness', 'Diarrhea'],
    'Foot and mouth disease': ['Fever', 'Lameness', 'Drooling', 'Vesicles on mouth', 'Foot lesions'],
    'Newcastle disease': ['Fever', 'Cough', 'Neurological signs', 'Loss of appetite', 'Diarrhea'],
    'Influenza - Equine': ['Fever', 'Cough', 'Nasal discharge', 'Lethargy', 'Loss of appetite'],
    'Rabies': ['Fever', 'Behavior change', 'Paralysis', 'Aggression', 'Hypersalivation'],
    'Brucellosis': ['Fever', 'Lethargy', 'Abortion', 'Loss of appetite', 'Joint swelling'],
}

def get_animal_name(species_desc):
    """Extract animal name from species description"""
    if pd.isna(species_desc):
        return 'Unknown'
    
    species_lower = str(species_desc).lower()
    
    for key, animal in SPECIES_MAPPING.items():
        if key in species_lower:
            return animal
    
    # Try to extract first meaningful word
    words = species_lower.split(',')
    if len(words) > 0:
        first_word = words[0].strip()
        if first_word and first_word != 'domestic' and first_word != 'wild':
            return first_word.title()
    
    return 'Unknown'

def get_disease_symptoms(disease_name):
    """Get standard symptoms for a disease"""
    for disease_key, symptoms in DISEASE_SYMPTOMS.items():
        if disease_key.lower() in disease_name.lower():
            return symptoms
    
    # Default symptoms if disease not mapped
    return ['Fever', 'Lethargy', 'Loss of appetite', 'Weakness', 'Behavioral change']

def extract_animal_diseases_from_outbreak(outbreak_file, output_file, backup_original=True):
    """
    Extract animal disease data from outbreak records
    """
    print("\n" + "="*60)
    print("🔗 INTEGRATING OUTBREAK DATA INTO ANIMAL DISEASE DATASET")
    print("="*60)
    
    try:
        # Read files
        print("\n📖 Reading files...")
        outbreak_df = pd.read_csv(outbreak_file)
        animal_df = pd.read_csv(output_file)
        
        print(f"   ✅ Outbreak data: {len(outbreak_df)} records")
        print(f"   ✅ Animal disease data: {len(animal_df)} records")
        
        # Create backup
        if backup_original:
            backup_file = f'Animal_Disease_dataset_backup_{datetime.now().strftime("%Y%m%d_%H%M%S")}.csv'
            animal_df.to_csv(backup_file, index=False)
            print(f"   ✅ Backup created: {backup_file}")
        
        # Filter confirmed cases only
        outbreak_confirmed = outbreak_df[outbreak_df['status'] == 'Confirmed'].copy()
        print(f"\n🔍 Confirmed cases in outbreak: {len(outbreak_confirmed)}")
        
        # Generate new animal disease records from outbreak
        new_records = []
        diseases_found = set()
        
        for idx, row in outbreak_confirmed.iterrows():
            disease = row['disease']
            species = row['speciesDescription']
            
            if pd.isna(disease) or disease.strip() == '':
                continue
            
            animal_name = get_animal_name(species)
            symptoms = get_disease_symptoms(disease)
            
            # Create record with available symptoms (pad with common ones if needed)
            new_record = {
                'AnimalName': animal_name,
                'symptoms1': symptoms[0] if len(symptoms) > 0 else 'Fever',
                'symptoms2': symptoms[1] if len(symptoms) > 1 else 'Lethargy',
                'symptoms3': symptoms[2] if len(symptoms) > 2 else 'Loss of appetite',
                'symptoms4': symptoms[3] if len(symptoms) > 3 else 'Weakness',
                'symptoms5': symptoms[4] if len(symptoms) > 4 else 'Behavioral change',
                'Dangerous': 'Yes' if 'swine fever' in disease.lower() or 'avian' in disease.lower() or 'rabies' in disease.lower() else 'No',
                'Disease': disease
            }
            
            new_records.append(new_record)
            diseases_found.add(disease)
        
        print(f"   ✅ New records extracted: {len(new_records)}")
        print(f"   ✅ Unique diseases from outbreak: {len(diseases_found)}")
        
        # Create dataframe from new records
        outbreak_animal_df = pd.DataFrame(new_records)
        
        # Combine with original data
        print("\n🔄 Merging datasets...")
        combined_df = pd.concat([animal_df, outbreak_animal_df], ignore_index=True)
        
        # Remove duplicates (same animal + same 5 symptoms + same disease)
        print("🔍 Removing duplicates...")
        initial_count = len(combined_df)
        combined_df = combined_df.drop_duplicates(
            subset=['AnimalName', 'symptoms1', 'symptoms2', 'symptoms3', 'symptoms4', 'symptoms5', 'Disease'],
            keep='first'
        )
        duplicates_removed = initial_count - len(combined_df)
        
        if duplicates_removed > 0:
            print(f"   ✅ Duplicates removed: {duplicates_removed}")
        
        # Save combined dataset
        print(f"\n💾 Saving combined dataset to {output_file}...")
        combined_df.to_csv(output_file, index=False)
        
        # Print summary
        print("\n" + "="*60)
        print("📊 INTEGRATION SUMMARY")
        print("="*60)
        print(f"Original records:        {len(animal_df):>6}")
        print(f"New from outbreak:       {len(outbreak_animal_df):>6}")
        print(f"Duplicates removed:      {duplicates_removed:>6}")
        print(f"Final total:             {len(combined_df):>6}")
        print("="*60)
        
        # Statistics
        print(f"\n🐾 Animal Types: {combined_df['AnimalName'].nunique()}")
        print(f"🦠 Disease Types: {combined_df['Disease'].nunique()}")
        
        print(f"\n📋 Top animals in dataset:")
        for animal, count in combined_df['AnimalName'].value_counts().head(10).items():
            print(f"   • {animal}: {count} records")
        
        print(f"\n🦠 Top diseases in dataset:")
        for disease, count in combined_df['Disease'].value_counts().head(10).items():
            print(f"   • {disease}: {count} records")
        
        print("\n✅ Integration completed successfully!")
        print("="*60)
        
        return True
        
    except Exception as e:
        print(f"\n❌ ERROR: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    extract_animal_diseases_from_outbreak('Outbreak_240817.csv', 'Animal_Disease_dataset.csv')
