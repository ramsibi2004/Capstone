#!/usr/bin/env python3
"""
Animal Disease Dataset Merger
This script merges the additional disease data into the main dataset
"""

import pandas as pd
import os
from datetime import datetime

def merge_datasets():
    """Merge additional disease data with the original dataset"""
    
    try:
        # File paths
        original_file = 'Animal_Disease_dataset.csv'
        additional_file = 'Additional_Disease_Data.csv'
        backup_file = f'Animal_Disease_dataset_backup_{datetime.now().strftime("%Y%m%d_%H%M%S")}.csv'
        
        # Check if files exist
        if not os.path.exists(original_file):
            print(f"❌ Error: {original_file} not found!")
            return False
        
        if not os.path.exists(additional_file):
            print(f"❌ Error: {additional_file} not found!")
            return False
        
        # Read datasets
        print("📖 Reading original dataset...")
        original_df = pd.read_csv(original_file)
        print(f"✅ Original dataset: {len(original_df)} rows")
        
        print("📖 Reading additional dataset...")
        additional_df = pd.read_csv(additional_file)
        print(f"✅ Additional dataset: {len(additional_df)} rows")
        
        # Create backup
        print(f"\n💾 Creating backup: {backup_file}")
        original_df.to_csv(backup_file, index=False)
        print(f"✅ Backup created successfully!")
        
        # Merge datasets
        print("\n🔄 Merging datasets...")
        merged_df = pd.concat([original_df, additional_df], ignore_index=True)
        print(f"✅ Merged dataset: {len(merged_df)} rows")
        
        # Remove duplicates if any (based on all columns except 'Dangerous')
        print("\n🔍 Checking for duplicates...")
        initial_count = len(merged_df)
        merged_df = merged_df.drop_duplicates(subset=['AnimalName', 'symptoms1', 'symptoms2', 'symptoms3', 'symptoms4', 'symptoms5', 'Disease'])
        duplicates_removed = initial_count - len(merged_df)
        if duplicates_removed > 0:
            print(f"⚠️  Removed {duplicates_removed} duplicate rows")
        else:
            print("✅ No duplicates found")
        
        # Save merged dataset
        print("\n💾 Saving merged dataset...")
        merged_df.to_csv(original_file, index=False)
        print(f"✅ Merged dataset saved to {original_file}")
        
        # Print summary
        print("\n" + "="*50)
        print("📊 MERGE SUMMARY")
        print("="*50)
        print(f"Original records:   {len(original_df):>5}")
        print(f"Additional records: {len(additional_df):>5}")
        print(f"Duplicates removed: {duplicates_removed:>5}")
        print(f"Final total:        {len(merged_df):>5}")
        print("="*50)
        
        # Verify column structure
        print("\n✅ Column verification:")
        print(f"Columns: {list(merged_df.columns)}")
        
        # Show unique animals and diseases
        print(f"\n🐾 Unique animals: {merged_df['AnimalName'].unique().tolist()}")
        print(f"🦠 Total unique diseases: {merged_df['Disease'].nunique()}")
        
        print("\n✨ Dataset merge completed successfully!")
        print(f"🔄 You can now retrain your ML model with the enhanced dataset")
        
        return True
    
    except Exception as e:
        print(f"\n❌ Error during merge: {str(e)}")
        return False

def main():
    """Main function"""
    print("\n" + "="*50)
    print("🔗 ANIMAL DISEASE DATASET MERGER")
    print("="*50 + "\n")
    
    if merge_datasets():
        print("\n✅ Process completed successfully!")
        print("📝 Next steps:")
        print("   1. Retrain your ML model with the updated dataset")
        print("   2. Restart your Flask application")
        print("   3. Test predictions with the improved model")
    else:
        print("\n❌ Process failed. Please check the error messages above.")

if __name__ == "__main__":
    main()
