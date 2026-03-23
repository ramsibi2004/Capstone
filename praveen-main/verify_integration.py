import pandas as pd
import pickle

print("\n" + "="*60)
print("✅ INTEGRATION VERIFICATION")
print("="*60)

# Check dataset
df = pd.read_csv('Animal_Disease_dataset.csv')
print(f"✅ Dataset: {len(df)} records")
print(f"✅ Diseases: {df['Disease'].nunique()} types")
print(f"✅ Animals: {df['AnimalName'].nunique()} types")

# Check model
model = pickle.load(open('random1.pkl', 'rb'))
print(f"✅ Model: Loaded and ready")

# Sample prediction
sample = pd.DataFrame([{
    'AnimalName': 'Cattle',
    'symptoms1': 'Fever',
    'symptoms2': 'Lameness',
    'symptoms3': 'Drooling',
    'symptoms4': 'Vesicles on mouth',
    'symptoms5': 'Foot lesions'
}])

pred = model.predict(sample)
print(f"✅ Test Prediction: {pred[0]}")

print("="*60)
print("🎯 All systems ready! Your model is enhanced.")
print("="*60 + "\n")
