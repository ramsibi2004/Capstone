# Test script to verify disease predictions
import pandas as pd
import pickle
from disease_database_complete import DISEASE_DATABASE

# Load the model and data
df = pd.read_csv('Animal_Disease_dataset.csv')
model = pickle.load(open("random1.pkl", "rb"))

print("="*60)
print("🔬 ANIMAL DISEASE PREDICTION TEST")
print("="*60)

# Test case 1: Copper Toxicity (from your screenshot)
test_case_1 = pd.DataFrame([{
    'AnimalName': 'Buffaloes',
    'symptoms1': 'Abdominal pain',
    'symptoms2': 'Abdominal destention',
    'symptoms3': 'Black on ear',
    'symptoms4': 'Bad smell',
    'symptoms5': 'Ataxia'
}])

print("\n📋 TEST CASE 1: Buffaloes with multiple symptoms")
print("-"*60)
print(f"Animal: {test_case_1['AnimalName'].values[0]}")
print(f"Symptoms: {', '.join([test_case_1[f'symptoms{i}'].values[0] for i in range(1,6)])}")

try:
    prediction_1 = model.predict(test_case_1)
    disease_predicted = prediction_1[0]
    print(f"\n✅ PREDICTION: {disease_predicted}")
    
    if disease_predicted in DISEASE_DATABASE:
        disease_info = DISEASE_DATABASE[disease_predicted]
        print(f"\n🎯 DISEASE INFORMATION FOUND!")
        print(f"   Severity: {disease_info['severity']}")
        print(f"   Description: {disease_info['description']}")
        print(f"   Symptoms: {disease_info['symptoms']}")
        print(f"   Recommended Diet:")
        for diet_item in disease_info['diet']:
            print(f"      ✓ {diet_item}")
        print(f"   Medicines & Treatment:")
        for med_item in disease_info['medicine']:
            print(f"      ✓ {med_item}")
    else:
        print(f"\n⚠️  Disease info not found in database")
        print(f"   Total diseases in database: {len(DISEASE_DATABASE)}")
        print(f"   Searching for similar names...")
        disease_lower = disease_predicted.lower()
        for db_disease in DISEASE_DATABASE.keys():
            if disease_lower in db_disease.lower() or db_disease.lower() in disease_lower:
                print(f"   Found similar: {db_disease}")
                
except Exception as e:
    print(f"❌ ERROR: {e}")

# Test case 2: Common dog disease
test_case_2 = pd.DataFrame([{
    'AnimalName': 'Dog',
    'symptoms1': 'Fever',
    'symptoms2': 'Diarrhea',
    'symptoms3': 'Vomiting',
    'symptoms4': 'Weight loss',
    'symptoms5': 'Dehydration'
}])

print("\n\n📋 TEST CASE 2: Dog with fever and diarrhea")
print("-"*60)
print(f"Animal: {test_case_2['AnimalName'].values[0]}")
print(f"Symptoms: {', '.join([test_case_2[f'symptoms{i}'].values[0] for i in range(1,6)])}")

try:
    prediction_2 = model.predict(test_case_2)
    disease_predicted = prediction_2[0]
    print(f"\n✅ PREDICTION: {disease_predicted}")
    
    if disease_predicted in DISEASE_DATABASE:
        disease_info = DISEASE_DATABASE[disease_predicted]
        print(f"\n🎯 DISEASE INFORMATION FOUND!")
        print(f"   Severity: {disease_info['severity']}")
        print(f"   Description: {disease_info['description']}")
        
except Exception as e:
    print(f"❌ ERROR: {e}")

print("\n\n📊 STATISTICS")
print("-"*60)
print(f"Total diseases in database: {len(DISEASE_DATABASE)}")
print(f"Model training data records: {len(df)}")
print(f"Unique diseases in training data: {df['Disease'].nunique()}")

# List first 20 diseases in database
print(f"\n🔍 First 20 diseases in database:")
for i, disease in enumerate(sorted(DISEASE_DATABASE.keys())[:20], 1):
    print(f"   {i:2d}. {disease}")

print("\n" + "="*60)
print("✨ Test completed!")
print("="*60)
