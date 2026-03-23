import numpy as np
import cv2
import os
import pickle
import warnings
from enhanced_image_dataset import (
    ENHANCED_DISEASE_FEATURES, 
    extract_all_image_features,
    create_synthetic_training_samples
)

warnings.filterwarnings('ignore')

def generate_synthetic_dataset(output_dir='synthetic_disease_images', num_samples_per_disease=200):
    """Generate comprehensive synthetic disease image dataset."""
    os.makedirs(output_dir, exist_ok=True)
    
    features_list = []
    labels_list = []
    
    print(f"Generating {num_samples_per_disease} synthetic samples per disease...")
    print(f"Target: {num_samples_per_disease * len(ENHANCED_DISEASE_FEATURES)} total training images\n")
    
    for disease_name in ENHANCED_DISEASE_FEATURES.keys():
        print(f"Generating {disease_name} samples...")
        
        disease_dir = os.path.join(output_dir, disease_name)
        os.makedirs(disease_dir, exist_ok=True)
        
        samples = create_synthetic_training_samples(disease_name, num_samples=num_samples_per_disease)
        
        if samples is None or len(samples) == 0:
            print(f"  Error: Could not generate samples for {disease_name}")
            continue
        
        for idx, sample_image in enumerate(samples):
            # Save image
            image_path = os.path.join(disease_dir, f'{disease_name}_{idx:04d}.jpg')
            cv2.imwrite(image_path, sample_image)
            
            # Extract features
            features = extract_all_image_features(sample_image)
            features_list.append(features)
            labels_list.append(disease_name)
            
            if (idx + 1) % 50 == 0:
                print(f"  ✓ Generated {idx + 1}/{num_samples_per_disease}")
        
        print(f"  ✓ Completed {disease_name}\n")
    
    print(f"Dataset generation complete!")
    print(f"Total images: {len(labels_list)}")
    print(f"Diseases: {len(set(labels_list))}")
    
    return features_list, labels_list


def create_feature_vector(features_dict):
    """Convert features dictionary to vector for ML."""
    feature_keys = [
        'mean_r', 'mean_g', 'mean_b', 'std_r', 'std_g', 'std_b',
        'max_r', 'max_g', 'max_b', 'min_r', 'min_g', 'min_b',
        'red_dominance', 'roughness', 'roughness_normalized', 'variance',
        'edge_density', 'laplacian_mean', 'laplacian_std', 'contour_count',
        'affected_area_ratio', 'avg_contour_area', 'max_contour_area', 'min_contour_area'
    ]
    
    vector = []
    for key in feature_keys:
        value = features_dict.get(key, 0)
        vector.append(value)
    
    return np.array(vector)


def train_image_model(output_dir='synthetic_disease_images'):
    """Train model on synthetic dataset."""
    from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
    from sklearn.preprocessing import StandardScaler
    from sklearn.model_selection import train_test_split
    
    print("\n" + "="*60)
    print("TRAINING IMAGE-BASED DISEASE PREDICTION MODEL")
    print("="*60 + "\n")
    
    # Check if dataset exists
    if not os.path.exists(output_dir):
        print(f"Dataset not found. Generating synthetic dataset...")
        features_list, labels_list = generate_synthetic_dataset(output_dir)
    else:
        print(f"Loading existing dataset from {output_dir}...")
        features_list = []
        labels_list = []
        
        for disease_name in ENHANCED_DISEASE_FEATURES.keys():
            disease_dir = os.path.join(output_dir, disease_name)
            if os.path.exists(disease_dir):
                for image_file in os.listdir(disease_dir):
                    if image_file.endswith(('.jpg', '.jpeg', '.png')):
                        image_path = os.path.join(disease_dir, image_file)
                        image = cv2.imread(image_path)
                        if image is not None:
                            features = extract_all_image_features(image)
                            features_list.append(features)
                            labels_list.append(disease_name)
        
        print(f"Loaded {len(features_list)} images")
    
    # Convert to feature vectors
    print("\nConverting features to vectors...")
    X = np.array([create_feature_vector(f) for f in features_list])
    y = np.array(labels_list)
    
    print(f"Feature matrix shape: {X.shape}")
    print(f"Classes: {np.unique(y)}\n")
    
    # Normalize features
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    
    # Train-test split
    X_train, X_test, y_train, y_test = train_test_split(
        X_scaled, y, test_size=0.2, random_state=42, stratify=y
    )
    
    print(f"Training set: {len(X_train)} samples")
    print(f"Test set: {len(X_test)} samples\n")
    
    # Train Random Forest
    print("Training Random Forest model...")
    rf_model = RandomForestClassifier(
        n_estimators=500,
        max_depth=25,
        min_samples_split=3,
        min_samples_leaf=2,
        max_features='sqrt',
        random_state=42,
        n_jobs=-1
    )
    rf_model.fit(X_train, y_train)
    rf_accuracy = rf_model.score(X_test, y_test)
    print(f"Random Forest Test Accuracy: {rf_accuracy*100:.2f}%\n")
    
    # Train Gradient Boosting
    print("Training Gradient Boosting model...")
    gb_model = GradientBoostingClassifier(
        n_estimators=300,
        max_depth=8,
        learning_rate=0.05,
        subsample=0.8,
        random_state=42
    )
    gb_model.fit(X_train, y_train)
    gb_accuracy = gb_model.score(X_test, y_test)
    print(f"Gradient Boosting Test Accuracy: {gb_accuracy*100:.2f}%\n")
    
    # Save best model
    if rf_accuracy >= gb_accuracy:
        print(f"[OK] Saving Random Forest model (accuracy: {rf_accuracy*100:.2f}%)")
        pickle.dump(rf_model, open('image_disease_model_rf.pkl', 'wb'))
        best_model = rf_model
        best_model_name = 'Random Forest'
        best_accuracy = rf_accuracy
    else:
        print(f"[OK] Saving Gradient Boosting model (accuracy: {gb_accuracy*100:.2f}%)")
        pickle.dump(gb_model, open('image_disease_model_gb.pkl', 'wb'))
        best_model = gb_model
        best_model_name = 'Gradient Boosting'
        best_accuracy = gb_accuracy
    
    # Save scaler
    pickle.dump(scaler, open('image_disease_scaler.pkl', 'wb'))
    print(f"[OK] Saving feature scaler\n")
    
    # Print feature importance
    if hasattr(best_model, 'feature_importances_'):
        feature_names = [
            'Mean R', 'Mean G', 'Mean B', 'Std R', 'Std G', 'Std B',
            'Max R', 'Max G', 'Max B', 'Min R', 'Min G', 'Min B',
            'Red Dominance', 'Roughness', 'Roughness Norm', 'Variance',
            'Edge Density', 'Laplacian Mean', 'Laplacian Std', 'Contour Count',
            'Affected Area', 'Avg Contour Area', 'Max Contour Area', 'Min Contour Area'
        ]
        
        importances = best_model.feature_importances_
        indices = np.argsort(importances)[::-1][:10]
        
        print("Top 10 Most Important Features:")
        for i, idx in enumerate(indices):
            print(f"  {i+1}. {feature_names[idx]}: {importances[idx]:.4f}")
    
    print(f"\n{'='*60}")
    print(f"Model Training Complete!")
    print(f"Best Model: {best_model_name} ({best_accuracy*100:.2f}% accuracy)")
    print(f"{'='*60}")
    
    return best_model, scaler


if __name__ == '__main__':
    # Generate dataset and train
    train_image_model()
