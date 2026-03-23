import numpy as np
import cv2
import warnings

warnings.filterwarnings('ignore')

# Enhanced disease visual features dataset
ENHANCED_DISEASE_FEATURES = {
    'Mange': {
        'color_profiles': {
            'dominant_colors': [(180, 100, 100), (200, 80, 80), (160, 120, 100)],
            'red_intensity': (150, 255),
            'green_intensity': (40, 120),
            'blue_intensity': (40, 120),
        },
        'texture_metrics': {
            'roughness_score': (0.65, 1.0),
            'variance': (40, 100),
            'edge_density': (0.7, 1.0),
            'granularity': (0.6, 0.95),
        },
        'pattern_features': {
            'patchy_coverage': True,
            'irregular_boundaries': True,
            'hair_loss_percentage': (40, 100),
            'inflammation_spots': (15, 100),
        },
        'size_features': {
            'affected_area_ratio': (0.15, 0.95),
            'lesion_count': (3, 50),
            'lesion_avg_size': (10, 150),
        },
    },
    'Ringworm': {
        'color_profiles': {
            'dominant_colors': [(150, 110, 80), (170, 130, 90), (140, 100, 70)],
            'red_intensity': (120, 190),
            'green_intensity': (80, 160),
            'blue_intensity': (60, 130),
        },
        'texture_metrics': {
            'roughness_score': (0.4, 0.7),
            'variance': (15, 50),
            'edge_density': (0.5, 0.8),
            'granularity': (0.4, 0.7),
        },
        'pattern_features': {
            'circular_pattern': True,
            'concentric_rings': True,
            'central_clearing': True,
            'defined_borders': True,
            'ring_diameter': (20, 80),
        },
        'size_features': {
            'affected_area_ratio': (0.05, 0.4),
            'lesion_count': (1, 10),
            'lesion_avg_size': (15, 60),
        },
    },
    'Skin Infection': {
        'color_profiles': {
            'dominant_colors': [(220, 60, 60), (200, 40, 40), (240, 80, 80)],
            'red_intensity': (180, 255),
            'green_intensity': (20, 100),
            'blue_intensity': (20, 100),
        },
        'texture_metrics': {
            'roughness_score': (0.7, 1.0),
            'variance': (50, 120),
            'edge_density': (0.8, 1.0),
            'granularity': (0.7, 1.0),
        },
        'pattern_features': {
            'weeping_appearance': True,
            'pustules_present': True,
            'discharge_visible': True,
            'spreading_pattern': True,
            'hot_spots': (5, 30),
        },
        'size_features': {
            'affected_area_ratio': (0.1, 0.8),
            'lesion_count': (5, 100),
            'lesion_avg_size': (5, 50),
        },
    },
    'Fungal Infection': {
        'color_profiles': {
            'dominant_colors': [(140, 120, 100), (160, 140, 110), (130, 110, 90)],
            'red_intensity': (100, 170),
            'green_intensity': (90, 170),
            'blue_intensity': (60, 140),
        },
        'texture_metrics': {
            'roughness_score': (0.35, 0.65),
            'variance': (20, 60),
            'edge_density': (0.4, 0.7),
            'granularity': (0.45, 0.75),
        },
        'pattern_features': {
            'scattered_patches': True,
            'well_demarcated': True,
            'scaling_visible': True,
            'dull_appearance': True,
        },
        'size_features': {
            'affected_area_ratio': (0.08, 0.5),
            'lesion_count': (2, 20),
            'lesion_avg_size': (10, 80),
        },
    },
    'Eczema': {
        'color_profiles': {
            'dominant_colors': [(180, 120, 120), (160, 100, 100), (190, 130, 130)],
            'red_intensity': (140, 210),
            'green_intensity': (70, 150),
            'blue_intensity': (70, 150),
        },
        'texture_metrics': {
            'roughness_score': (0.55, 0.8),
            'variance': (25, 70),
            'edge_density': (0.5, 0.8),
            'granularity': (0.5, 0.8),
        },
        'pattern_features': {
            'dry_patches': True,
            'itching_signs': True,
            'redness_variable': True,
            'thickened_skin': True,
        },
        'size_features': {
            'affected_area_ratio': (0.1, 0.6),
            'lesion_count': (3, 25),
            'lesion_avg_size': (15, 100),
        },
    },
    'Mite Infestation': {
        'color_profiles': {
            'dominant_colors': [(170, 110, 110), (190, 130, 130), (160, 100, 100)],
            'red_intensity': (140, 230),
            'green_intensity': (60, 140),
            'blue_intensity': (60, 140),
        },
        'texture_metrics': {
            'roughness_score': (0.6, 0.9),
            'variance': (35, 90),
            'edge_density': (0.6, 0.95),
            'granularity': (0.55, 0.9),
        },
        'pattern_features': {
            'burrows_visible': True,
            'severe_itching_signs': True,
            'crust_formation': True,
            'secondary_infection_risk': True,
        },
        'size_features': {
            'affected_area_ratio': (0.2, 0.9),
            'lesion_count': (20, 200),
            'lesion_avg_size': (2, 20),
        },
    },
    'Healthy Skin': {
        'color_profiles': {
            'dominant_colors': [(200, 160, 140), (210, 170, 150), (190, 150, 130)],
            'red_intensity': (150, 220),
            'green_intensity': (120, 200),
            'blue_intensity': (100, 180),
        },
        'texture_metrics': {
            'roughness_score': (0.0, 0.3),
            'variance': (0, 20),
            'edge_density': (0.0, 0.3),
            'granularity': (0.0, 0.3),
        },
        'pattern_features': {
            'uniform_appearance': True,
            'no_lesions': True,
            'clear_hair': True,
            'smooth_surface': True,
        },
        'size_features': {
            'affected_area_ratio': (0.0, 0.05),
            'lesion_count': 0,
            'lesion_avg_size': 0,
        },
    },
}


def extract_color_features(image):
    """Extract comprehensive color features from image."""
    if len(image.shape) == 2:
        image = cv2.cvtColor(image, cv2.COLOR_GRAY2BGR)
    
    # Convert BGR to RGB for analysis
    image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    
    # Split channels
    r_channel = image_rgb[:, :, 0]
    g_channel = image_rgb[:, :, 1]
    b_channel = image_rgb[:, :, 2]
    
    features = {
        'mean_r': np.mean(r_channel),
        'mean_g': np.mean(g_channel),
        'mean_b': np.mean(b_channel),
        'std_r': np.std(r_channel),
        'std_g': np.std(g_channel),
        'std_b': np.std(b_channel),
        'max_r': np.max(r_channel),
        'max_g': np.max(g_channel),
        'max_b': np.max(b_channel),
        'min_r': np.min(r_channel),
        'min_g': np.min(g_channel),
        'min_b': np.min(b_channel),
    }
    
    # Red intensity ratio
    features['red_dominance'] = np.mean(r_channel) / (np.mean(g_channel) + np.mean(b_channel) + 1)
    
    return features


def extract_texture_features(image):
    """Extract texture features using Laplacian variance and edge detection."""
    if len(image.shape) == 3:
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    else:
        gray = image
    
    # Laplacian variance (roughness)
    laplacian = cv2.Laplacian(gray, cv2.CV_64F)
    roughness = np.var(laplacian)
    
    # Edges
    edges = cv2.Canny(gray, 50, 150)
    edge_density = np.sum(edges > 0) / edges.size
    
    # Local variance
    variance = np.var(gray)
    
    # Texture features
    features = {
        'roughness': roughness,
        'roughness_normalized': min(roughness / 100, 1.0),
        'variance': variance,
        'edge_density': edge_density,
        'laplacian_mean': np.mean(np.abs(laplacian)),
        'laplacian_std': np.std(laplacian),
    }
    
    return features


def extract_contour_features(image):
    """Extract contour and shape features."""
    if len(image.shape) == 3:
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    else:
        gray = image
    
    # Use adaptive thresholding to find lesions
    # Lesions are typically darker or lighter than surrounding skin
    adaptive_thresh = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, 
                                          cv2.THRESH_BINARY, 11, 2)
    
    # Also try the inverse
    adaptive_thresh_inv = cv2.bitwise_not(adaptive_thresh)
    
    # Use the one with more variation (more likely to be lesions)
    var1 = np.var(adaptive_thresh)
    var2 = np.var(adaptive_thresh_inv)
    
    binary = adaptive_thresh if var1 > var2 else adaptive_thresh_inv
    
    # Find contours
    contours, _ = cv2.findContours(binary, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    
    # Filter contours by size
    min_area = 50
    max_area = gray.size * 0.9  # Max 90% of image
    valid_contours = [cnt for cnt in contours if min_area < cv2.contourArea(cnt) < max_area]
    
    affected_pixels = sum(cv2.contourArea(cnt) for cnt in valid_contours)
    affected_ratio = affected_pixels / gray.size
    
    features = {
        'contour_count': len(valid_contours),
        'affected_area_ratio': affected_ratio,
    }
    
    if len(valid_contours) > 0:
        areas = [cv2.contourArea(cnt) for cnt in valid_contours]
        features['avg_contour_area'] = np.mean(areas)
        features['max_contour_area'] = np.max(areas)
        features['min_contour_area'] = np.min(areas)
    else:
        features['avg_contour_area'] = 0
        features['max_contour_area'] = 0
        features['min_contour_area'] = 0
    
    return features


def extract_all_image_features(image):
    """Extract all features from image for disease detection."""
    color_feat = extract_color_features(image)
    texture_feat = extract_texture_features(image)
    contour_feat = extract_contour_features(image)
    
    # Combine all features
    all_features = {**color_feat, **texture_feat, **contour_feat}
    
    return all_features


def create_synthetic_training_samples(disease_name, num_samples=100, image_size=(256, 256)):
    """Generate synthetic training samples for a disease."""
    if disease_name not in ENHANCED_DISEASE_FEATURES:
        return None
    
    disease_specs = ENHANCED_DISEASE_FEATURES[disease_name]
    samples = []
    
    for _ in range(num_samples):
        # Get target feature ranges
        color_profile = disease_specs['color_profiles']
        texture_profile = disease_specs['texture_metrics']
        size_profile = disease_specs['size_features']
        
        # Create base image with disease-appropriate background color
        if disease_name == 'Healthy Skin':
            # Healthy skin has uniform color within expected ranges
            r_bg = np.random.randint(color_profile['red_intensity'][0], 
                                   color_profile['red_intensity'][1])
            g_bg = np.random.randint(color_profile['green_intensity'][0], 
                                   color_profile['green_intensity'][1])
            b_bg = np.random.randint(color_profile['blue_intensity'][0], 
                                   color_profile['blue_intensity'][1])
            image = np.full((image_size[0], image_size[1], 3), (b_bg, g_bg, r_bg), dtype=np.uint8)
        else:
            # For diseased skin, start with a base that's slightly off from healthy
            r_bg = np.random.randint(180, 220)  # Slightly reddish base
            g_bg = np.random.randint(150, 190)
            b_bg = np.random.randint(130, 170)
            image = np.full((image_size[0], image_size[1], 3), (b_bg, g_bg, r_bg), dtype=np.uint8)
        
        # Determine affected area ratio
        affected_ratio = np.random.uniform(size_profile['affected_area_ratio'][0], 
                                         size_profile['affected_area_ratio'][1])
        
        # Calculate affected pixels
        total_pixels = image_size[0] * image_size[1]
        affected_pixels = int(total_pixels * affected_ratio)
        
        # Apply disease-specific lesion color within expected ranges
        r_intensity = np.random.randint(color_profile['red_intensity'][0], 
                                      color_profile['red_intensity'][1])
        g_intensity = np.random.randint(color_profile['green_intensity'][0], 
                                      color_profile['green_intensity'][1])
        b_intensity = np.random.randint(color_profile['blue_intensity'][0], 
                                      color_profile['blue_intensity'][1])
        
        primary_color = (b_intensity, g_intensity, r_intensity)  # BGR format for OpenCV
        
        # Create lesions/affected areas based on disease type
        if disease_name == 'Ringworm':
            # Create multiple small circular rings
            lesion_count = np.random.randint(1, 5)  # 1-4 rings
            avg_lesion_area = affected_pixels / lesion_count
            lesion_radius = int(np.sqrt(avg_lesion_area / np.pi))
            lesion_radius = max(15, min(lesion_radius, 40))  # Reasonable ring size
            
            for _ in range(lesion_count):
                center = (np.random.randint(lesion_radius+10, image_size[1]-lesion_radius-10), 
                         np.random.randint(lesion_radius+10, image_size[0]-lesion_radius-10))
                thickness = max(2, lesion_radius // 8)
                cv2.circle(image, center, lesion_radius, primary_color, thickness)
                cv2.circle(image, center, max(lesion_radius-10, 5), (200, 160, 140), -1)
            
        elif disease_name == 'Healthy Skin':
            # No lesions for healthy skin - just uniform background
            # Keep the base color and add minimal noise
            pass  # Don't create any lesions
            
        else:
            # Create random patches for other diseases with controlled area
            lesion_count = np.random.randint(size_profile['lesion_count'][0], 
                                           size_profile['lesion_count'][1])
            avg_lesion_area = affected_pixels / max(lesion_count, 1)
            lesion_radius = int(np.sqrt(avg_lesion_area / np.pi))
            lesion_radius = max(5, min(lesion_radius, 50))
            
            for _ in range(lesion_count):
                x = np.random.randint(lesion_radius, image_size[1]-lesion_radius)
                y = np.random.randint(lesion_radius, image_size[0]-lesion_radius)
                cv2.circle(image, (x, y), lesion_radius, primary_color, -1)
        
        # Add texture based on disease profile
        roughness_target = np.random.uniform(texture_profile['roughness_score'][0],
                                           texture_profile['roughness_score'][1])
        
        # Add noise to achieve target roughness
        noise_level = roughness_target * 20  # Scale noise level
        texture = np.random.normal(0, noise_level, image.shape)
        image = np.clip(image + texture, 0, 255).astype(np.uint8)
        
        samples.append(image)
    
    return samples


def compare_with_disease_profiles(features, disease_name):
    """Compare extracted features with disease profile."""
    if disease_name not in ENHANCED_DISEASE_FEATURES:
        return 0.0
    
    profile = ENHANCED_DISEASE_FEATURES[disease_name]
    total_score = 0.0
    weight_sum = 0.0
    
    # Color matching with weighted scoring
    if 'mean_r' in features and 'mean_g' in features and 'mean_b' in features:
        r_val = features['mean_r']
        g_val = features['mean_g']
        b_val = features['mean_b']
        
        r_range = profile['color_profiles']['red_intensity']
        g_range = profile['color_profiles']['green_intensity']
        b_range = profile['color_profiles']['blue_intensity']
        
        # Calculate how well each color component matches (closer to center = higher score)
        r_score = calculate_range_score(r_val, r_range)
        g_score = calculate_range_score(g_val, g_range)
        b_score = calculate_range_score(b_val, b_range)
        
        color_score = (r_score + g_score + b_score) / 3
        total_score += color_score * 0.4  # 40% weight for color
        weight_sum += 0.4
    
    # Texture matching
    if 'roughness_normalized' in features:
        roughness = features['roughness_normalized']
        roughness_range = profile['texture_metrics']['roughness_score']
        roughness_score = calculate_range_score(roughness, roughness_range)
        total_score += roughness_score * 0.3  # 30% weight for texture
        weight_sum += 0.3
    
    # Edge density matching
    if 'edge_density' in features:
        edge_density = features['edge_density']
        edge_range = profile['texture_metrics']['edge_density']
        edge_score = calculate_range_score(edge_density, edge_range)
        total_score += edge_score * 0.2  # 20% weight for edges
        weight_sum += 0.2
    
    # Area matching
    if 'affected_area_ratio' in features:
        area_ratio = features['affected_area_ratio']
        area_range = profile['size_features']['affected_area_ratio']
        area_score = calculate_range_score(area_ratio, area_range)
        total_score += area_score * 0.1  # 10% weight for area
        weight_sum += 0.1
    
    if weight_sum == 0:
        return 0.0
    
    return total_score / weight_sum


def calculate_range_score(value, range_tuple):
    """Calculate score based on how well value fits within range (0-1 scale)."""
    min_val, max_val = range_tuple
    range_size = max_val - min_val
    
    if range_size == 0:
        return 1.0 if value == min_val else 0.0
    
    # Calculate distance from center of range
    center = (min_val + max_val) / 2
    distance = abs(value - center)
    max_distance = range_size / 2
    
    # Score decreases linearly from center to edges
    if distance <= max_distance:
        return 1.0 - (distance / max_distance) * 0.5  # Max score 1.0, min score 0.5 within range
    else:
        # Outside range, score decreases further
        outside_distance = distance - max_distance
        return max(0.0, 0.5 - (outside_distance / max_distance) * 0.5)


def predict_disease_from_image_enhanced(image):
    """Enhanced disease prediction from image array or path."""
    try:
        # Handle both image array and image path
        if isinstance(image, str):
            image_data = cv2.imread(image)
            if image_data is None:
                return {'error': 'Could not read image', 'confidence': 0}
        else:
            # Assume it's already an image array
            image_data = image
            # Convert RGB to BGR if needed
            if len(image_data.shape) == 3 and image_data.shape[2] == 3:
                image_data = cv2.cvtColor(image_data, cv2.COLOR_RGB2BGR)
        
        # Resize for consistency
        image_data = cv2.resize(image_data, (256, 256))
        
        # Extract features
        features = extract_all_image_features(image_data)
        
        # Score against all diseases with improved weighting
        disease_scores = {}
        for disease_name in ENHANCED_DISEASE_FEATURES.keys():
            score = compare_with_disease_profiles(features, disease_name)
            disease_scores[disease_name] = score
        
        # Get predictions sorted by confidence
        sorted_diseases = sorted(disease_scores.items(), key=lambda x: x[1], reverse=True)
        
        if not sorted_diseases or sorted_diseases[0][1] == 0:
            return {
                'disease': 'Unable to detect',
                'confidence': 0,
                'all_scores': disease_scores,
                'error': 'No clear disease pattern detected'
            }
        
        predicted_disease = sorted_diseases[0][0]
        confidence = sorted_diseases[0][1]
        
        # Normalize confidence
        total_score = sum(score for _, score in sorted_diseases)
        confidence_normalized = (confidence / total_score * 100) if total_score > 0 else 0
        
        return {
            'disease': predicted_disease,
            'confidence': round(confidence_normalized, 2),
            'all_scores': {k: round(v, 4) for k, v in disease_scores.items()},
            'top_3': [(name, round(score, 4)) for name, score in sorted_diseases[:3]],
            'features': {k: round(v, 4) if isinstance(v, (int, float)) else v for k, v in features.items()}
        }
    
    except Exception as e:
        return {'error': str(e), 'confidence': 0}


def analyze_image_features(image_path):
    """Analyze and return detailed image features."""
    try:
        image = cv2.imread(image_path)
        if image is None:
            return {'error': 'Could not read image'}
        
        image = cv2.resize(image, (256, 256))
        features = extract_all_image_features(image)
        
        return {
            'color_features': {k: v for k, v in features.items() if 'r' in k or 'g' in k or 'b' in k or 'dominance' in k},
            'texture_features': {k: v for k, v in features.items() if 'roughness' in k or 'variance' in k or 'edge' in k or 'laplacian' in k},
            'contour_features': {k: v for k, v in features.items() if 'contour' in k or 'area' in k},
        }
    
    except Exception as e:
        return {'error': str(e)}
