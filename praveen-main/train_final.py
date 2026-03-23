#!/usr/bin/env python
"""
Complete Animal Disease Prediction Model Training
Trains model on entire dataset with optimized hyperparameters
"""

import pandas as pd
import numpy as np
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import make_column_transformer
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import make_pipeline
import pickle
import warnings

warnings.filterwarnings('ignore')

print("\n" + "="*70)
print("🔬 ANIMAL DISEASE PREDICTION MODEL TRAINING")
print("="*70 + "\n")

# ==================== LOAD DATA ====================
print("📂 Loading dataset...")
try:
    df = pd.read_csv('Animal_Disease_dataset.csv')
    print(f"   ✅ Records loaded: {len(df)}")
    print(f"   ✅ Unique animals: {df['AnimalName'].nunique()}")
    print(f"   ✅ Unique diseases: {df['Disease'].nunique()}")
except Exception as e:
    print(f"   ❌ Error loading dataset: {e}")
    exit(1)

# ==================== PREPARE DATA ====================
print("\n📊 Preparing data...")
X = df.drop(['Dangerous', 'Disease'], axis=1)
y = df['Disease']

print(f"   ✅ Features shape: {X.shape}")
print(f"   ✅ Target shape: {y.shape}")

# ==================== SPLIT DATA ====================
print("\n✂️ Splitting data into train/test...")
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

print(f"   ✅ Training samples: {len(X_train)}")
print(f"   ✅ Testing samples: {len(X_test)}")

# ==================== CREATE TRANSFORMER ====================
print("\n🔄 Creating feature transformer...")
transformer = make_column_transformer(
    (OneHotEncoder(handle_unknown='ignore'),
     ['AnimalName', 'symptoms1', 'symptoms2', 'symptoms3', 'symptoms4', 'symptoms5']),
    remainder='passthrough'
)
print("   ✅ Transformer created")

# ==================== CREATE MODEL ====================
print("\n🤖 Creating Random Forest model...")
rf_model = RandomForestClassifier(
    n_estimators=500,        # Number of trees
    max_depth=30,            # Maximum tree depth
    min_samples_split=2,     # Minimum samples to split node
    min_samples_leaf=1,      # Minimum samples in leaf
    max_features='sqrt',     # Number of features to consider
    random_state=42,         # For reproducibility
    n_jobs=-1,               # Use all CPU cores
    verbose=1                # Show progress
)
print("   ✅ Model created with optimized hyperparameters")

# ==================== CREATE PIPELINE ====================
print("\n🔗 Creating pipeline...")
pipe = make_pipeline(transformer, rf_model)
print("   ✅ Pipeline created")

# ==================== TRAIN MODEL ====================
print("\n🚀 Training model (this may take a few minutes)...")
print("   Processing features and training trees...\n")

pipe.fit(X_train, y_train)
print("\n   ✅ Training completed")

# ==================== EVALUATE MODEL ====================
print("\n📈 Evaluating model...")

train_accuracy = pipe.score(X_train, y_train)
test_accuracy = pipe.score(X_test, y_test)

print(f"   ✅ Training Accuracy: {train_accuracy*100:.2f}%")
print(f"   ✅ Testing Accuracy: {test_accuracy*100:.2f}%")

# Check for overfitting
difference = (train_accuracy - test_accuracy) * 100
if difference > 15:
    print(f"   ⚠️  Possible overfitting detected (diff: {difference:.2f}%)")
else:
    print(f"   ✅ Model generalization: Good (diff: {difference:.2f}%)")

# ==================== SAVE MODEL ====================
print("\n💾 Saving model...")
try:
    pickle.dump(pipe, open('random1.pkl', 'wb'))
    print("   ✅ Model saved as 'random1.pkl'")
except Exception as e:
    print(f"   ❌ Error saving model: {e}")
    exit(1)

# ==================== SUMMARY ====================
print("\n" + "="*70)
print("✨ TRAINING SUMMARY")
print("="*70)
print(f"Total Records Used:      {len(df)}")
print(f"Training Records:        {len(X_train)}")
print(f"Testing Records:         {len(X_test)}")
print(f"Number of Animals:       {df['AnimalName'].nunique()}")
print(f"Number of Diseases:      {df['Disease'].nunique()}")
print(f"Training Accuracy:       {train_accuracy*100:.2f}%")
print(f"Testing Accuracy:        {test_accuracy*100:.2f}%")
print("="*70)

# ==================== NEXT STEPS ====================
print("\n📋 Next Steps:")
print("   1. Ensure 'templates/index.html' is in templates folder")
print("   2. Run: python AnimalDisease.py")
print("   3. Open: http://127.0.0.1:5000")
print("   4. Test predictions with symptoms")
print("   5. Upload images for visual analysis")
print("\n✅ Model training complete! Ready to use.\n")
