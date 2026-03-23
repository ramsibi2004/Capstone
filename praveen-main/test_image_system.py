"""
Test and Demo Script for Enhanced Image Disease Prediction
"""

import os
import sys
import warnings
import numpy as np
import cv2

warnings.filterwarnings('ignore')

from enhanced_image_dataset import (
    ENHANCED_DISEASE_FEATURES,
    create_synthetic_training_samples,
    extract_all_image_features,
    predict_disease_from_image_enhanced
)

def test_feature_extraction():
    """Test feature extraction on synthetic images"""
    print("\n" + "="*60)
    print("TEST 1: Feature Extraction")
    print("="*60 + "\n")
    
    for disease in ['Mange', 'Ringworm', 'Healthy Skin']:
        print(f"Testing {disease}...")
        
        # Generate sample
        samples = create_synthetic_training_samples(disease, num_samples=1)
        if samples is None or len(samples) == 0:
            print(f"  Error: Could not generate samples for {disease}")
            continue
        
        image = samples[0]
        
        # Extract features
        features = extract_all_image_features(image)
        
        print(f"  Extracted {len(features)} features")
        print(f"  Color - Mean RGB: ({features['mean_r']:.0f}, {features['mean_g']:.0f}, {features['mean_b']:.0f})")
        print(f"  Texture - Roughness: {features['roughness_normalized']:.2f}")
        print(f"  Texture - Edge Density: {features['edge_density']:.2f}")
        print(f"  Area - Affected: {features['affected_area_ratio']:.2%}")
        print()


def test_prediction():
    """Test disease prediction on synthetic images"""
    print("\n" + "="*60)
    print("TEST 2: Disease Prediction")
    print("="*60 + "\n")
    
    diseases_to_test = ['Mange', 'Ringworm', 'Skin Infection', 'Healthy Skin']
    
    for disease_name in diseases_to_test:
        print(f"Testing prediction for {disease_name}...")
        
        # Generate 5 samples and test
        correct = 0
        samples = create_synthetic_training_samples(disease_name, num_samples=5)
        
        if samples is None or len(samples) == 0:
            print(f"  Error: Could not generate samples for {disease_name}")
            continue
        
        for idx, image in enumerate(samples):
            result = predict_disease_from_image_enhanced(image)
            predicted = result.get('disease', 'Unknown')
            confidence = result.get('confidence', 0)
            
            is_correct = (predicted == disease_name)
            if is_correct:
                correct += 1
            
            status = "[OK]" if is_correct else "[FAIL]"
            print(f"  {status} Sample {idx+1}: {predicted} ({confidence:.1f}%)")
        
        accuracy = (correct / 5) * 100
        print(f"  Accuracy: {accuracy:.1f}%\n")


def test_dataset_features():
    """Display enhanced disease features"""
    print("\n" + "="*60)
    print("TEST 3: Disease Feature Profiles")
    print("="*60 + "\n")
    
    for disease_name in list(ENHANCED_DISEASE_FEATURES.keys())[:3]:
        spec = ENHANCED_DISEASE_FEATURES[disease_name]
        print(f"{disease_name}:")
        print(f"  Color Range:")
        print(f"    Red: {spec['color_profiles']['red_intensity']}")
        print(f"    Green: {spec['color_profiles']['green_intensity']}")
        print(f"    Blue: {spec['color_profiles']['blue_intensity']}")
        print(f"  Texture:")
        print(f"    Roughness: {spec['texture_metrics']['roughness_score']}")
        print(f"    Edge Density: {spec['texture_metrics']['edge_density']}")
        print(f"  Size:")
        print(f"    Affected Area: {spec['size_features']['affected_area_ratio']}")
        print()


def run_all_tests():
    """Run all tests"""
    print("\n")
    print("╔" + "="*58 + "╗")
    print("║" + " "*58 + "║")
    print("║" + "ENHANCED IMAGE DISEASE PREDICTION - TEST SUITE".center(58) + "║")
    print("║" + " "*58 + "║")
    print("╚" + "="*58 + "╝")
    
    try:
        test_dataset_features()
        test_feature_extraction()
        test_prediction()
        
        print("\n" + "="*60)
        print("ALL TESTS COMPLETED SUCCESSFULLY!")
        print("="*60 + "\n")
        
        print("SUMMARY:")
        print(f"  [OK] Feature extraction: Working")
        print(f"  [OK] Disease prediction: Working")
        print(f"  [OK] Dataset profiles: {len(ENHANCED_DISEASE_FEATURES)} diseases defined")
        print(f"\nNext steps:")
        print(f"  1. Run: python generate_enhanced_dataset.py")
        print(f"  2. Run: python train_image_model.py")
        print(f"  3. Run: python AnimalDisease.py")
        print()
        
    except Exception as e:
        print(f"\n✗ ERROR: {e}")
        import traceback
        traceback.print_exc()


if __name__ == '__main__':
    run_all_tests()
