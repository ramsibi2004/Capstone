# Disease Image Classification Dataset
# Contains visual characteristics of diseases for image-based disease detection

import numpy as np
import warnings

warnings.filterwarnings('ignore')

DISEASE_IMAGE_DATASET = {
    'Mange': {
        'visual_characteristics': {
            'color_indicators': ['reddish', 'brownish', 'inflamed', 'raw'],
            'texture_indicators': ['scabby', 'crusty', 'flaky', 'rough'],
            'pattern_indicators': ['patchy', 'irregular', 'scaling', 'erosion'],
            'hair_indicators': ['hair_loss', 'alopecia', 'bald_patches', 'thinning']
        },
        'color_range': {
            'red_range': [120, 255],
            'green_range': [60, 150],
            'blue_range': [60, 150],
            'average_brightness': 'medium-high'
        },
        'texture_range': {
            'variance': [30, 80],
            'edge_density': 'high',
            'pattern_complexity': 'high'
        },
        'severity_indicators': {
            'coverage_area': 'variable',
            'inflammation_level': 'high',
            'skin_damage': 'significant'
        },
        'description': 'Parasitic skin disease causing severe itching, hair loss, and skin damage'
    },
    
    'Ringworm': {
        'visual_characteristics': {
            'color_indicators': ['brown', 'reddish-brown', 'circular', 'ring-shaped'],
            'texture_indicators': ['scaling', 'crusting', 'flaky', 'slightly raised'],
            'pattern_indicators': ['circular_lesions', 'concentric_rings', 'defined_borders', 'central_clearing'],
            'hair_indicators': ['hair_loss_circular', 'broken_hair', 'stubble']
        },
        'color_range': {
            'red_range': [100, 180],
            'green_range': [80, 140],
            'blue_range': [60, 120],
            'average_brightness': 'medium'
        },
        'texture_range': {
            'variance': [20, 60],
            'edge_density': 'medium-high',
            'pattern_complexity': 'medium'
        },
        'severity_indicators': {
            'coverage_area': 'localized',
            'inflammation_level': 'medium',
            'skin_damage': 'moderate'
        },
        'description': 'Fungal infection causing circular hair loss and scaling lesions'
    },
    
    'Skin Infection': {
        'visual_characteristics': {
            'color_indicators': ['red', 'inflamed', 'purulent', 'discolored'],
            'texture_indicators': ['weeping', 'moist', 'crusty', 'pustules'],
            'pattern_indicators': ['irregular', 'focal', 'spreading', 'wet_appearance'],
            'discharge_indicators': ['pus', 'exudate', 'blood-tinged', 'drainage']
        },
        'color_range': {
            'red_range': [150, 255],
            'green_range': [40, 120],
            'blue_range': [40, 120],
            'average_brightness': 'high-red'
        },
        'texture_range': {
            'variance': [40, 100],
            'edge_density': 'very-high',
            'pattern_complexity': 'high'
        },
        'severity_indicators': {
            'coverage_area': 'variable',
            'inflammation_level': 'very-high',
            'skin_damage': 'severe'
        },
        'description': 'Bacterial or fungal infection with inflammation and discharge'
    },
    
    'Fungal Infection': {
        'visual_characteristics': {
            'color_indicators': ['brown', 'tan', 'discolored', 'darkened'],
            'texture_indicators': ['scaling', 'peeling', 'dry', 'flaky'],
            'pattern_indicators': ['scattered', 'patches', 'well-demarcated', 'overlapping'],
            'hair_indicators': ['dull_hair', 'brittle', 'loss_in_patches']
        },
        'color_range': {
            'red_range': [110, 170],
            'green_range': [100, 160],
            'blue_range': [70, 130],
            'average_brightness': 'medium'
        },
        'texture_range': {
            'variance': [25, 65],
            'edge_density': 'medium',
            'pattern_complexity': 'medium'
        },
        'severity_indicators': {
            'coverage_area': 'multiple_patches',
            'inflammation_level': 'medium-low',
            'skin_damage': 'moderate'
        },
        'description': 'Fungal infection causing scaling and hair damage'
    },
    
    'Allergic Dermatitis': {
        'visual_characteristics': {
            'color_indicators': ['red', 'pink', 'inflamed', 'blotchy'],
            'texture_indicators': ['swollen', 'bumpy', 'urticarial', 'smooth_edema'],
            'pattern_indicators': ['variable', 'reactive', 'rapid_onset', 'well-demarcated'],
            'hair_indicators': ['intact_hair', 'no_hair_loss', 'normal_appearance']
        },
        'color_range': {
            'red_range': [130, 220],
            'green_range': [70, 140],
            'blue_range': [80, 150],
            'average_brightness': 'medium-high'
        },
        'texture_range': {
            'variance': [15, 45],
            'edge_density': 'low-medium',
            'pattern_complexity': 'low-medium'
        },
        'severity_indicators': {
            'coverage_area': 'variable',
            'inflammation_level': 'high',
            'skin_damage': 'minimal'
        },
        'description': 'Allergic reaction causing inflammation without significant damage'
    },
    
    'Pyoderma': {
        'visual_characteristics': {
            'color_indicators': ['red', 'purulent', 'yellow-tinged', 'infected'],
            'texture_indicators': ['pustules', 'papules', 'crusting', 'weeping'],
            'pattern_indicators': ['focal', 'clusters', 'spreading', 'multiple_lesions'],
            'discharge_indicators': ['pus', 'serum', 'blood', 'exudate']
        },
        'color_range': {
            'red_range': [140, 255],
            'green_range': [60, 140],
            'blue_range': [50, 120],
            'average_brightness': 'high'
        },
        'texture_range': {
            'variance': [35, 90],
            'edge_density': 'very-high',
            'pattern_complexity': 'high'
        },
        'severity_indicators': {
            'coverage_area': 'multiple_focal',
            'inflammation_level': 'very-high',
            'skin_damage': 'severe'
        },
        'description': 'Bacterial skin infection with pustule formation'
    },
    
    'Anemia': {
        'visual_characteristics': {
            'color_indicators': ['pale', 'whitish', 'bloodless', 'washed-out'],
            'texture_indicators': ['normal', 'smooth', 'no_lesions', 'thin'],
            'pattern_indicators': ['generalized', 'uniform', 'overall_appearance', 'no_focal'],
            'mucous_indicators': ['pale_gums', 'pale_lips', 'pale_skin']
        },
        'color_range': {
            'red_range': [60, 120],
            'green_range': [80, 150],
            'blue_range': [90, 160],
            'average_brightness': 'low-medium'
        },
        'texture_range': {
            'variance': [5, 20],
            'edge_density': 'low',
            'pattern_complexity': 'very-low'
        },
        'severity_indicators': {
            'coverage_area': 'systemic',
            'inflammation_level': 'none',
            'skin_damage': 'none'
        },
        'description': 'General lack of pigmentation and color indicating low red blood cells'
    },
    
    'Jaundice': {
        'visual_characteristics': {
            'color_indicators': ['yellow', 'icteric', 'greenish-yellow', 'sallow'],
            'texture_indicators': ['normal', 'glossy', 'biliary_staining', 'discolored'],
            'pattern_indicators': ['generalized', 'uniform', 'eyes_affected', 'gums_affected'],
            'mucous_indicators': ['yellow_gums', 'yellow_sclera', 'yellow_ears']
        },
        'color_range': {
            'red_range': [100, 180],
            'green_range': [120, 200],
            'blue_range': [40, 100],
            'average_brightness': 'medium-high-yellow'
        },
        'texture_range': {
            'variance': [5, 20],
            'edge_density': 'low',
            'pattern_complexity': 'very-low'
        },
        'severity_indicators': {
            'coverage_area': 'systemic',
            'inflammation_level': 'none',
            'liver_dysfunction': 'present'
        },
        'description': 'Liver dysfunction causing yellow discoloration of skin and mucous membranes'
    },
    
    'Scabies': {
        'visual_characteristics': {
            'color_indicators': ['red', 'irritated', 'inflamed', 'excoriated'],
            'texture_indicators': ['burrows', 'linear_marks', 'crusty', 'scaling'],
            'pattern_indicators': ['linear_burrows', 'multiple_tracks', 'specific_locations', 'symmetrical'],
            'itching_signs': ['excoriation', 'self_trauma', 'scratch_marks']
        },
        'color_range': {
            'red_range': [130, 200],
            'green_range': [80, 140],
            'blue_range': [80, 140],
            'average_brightness': 'medium'
        },
        'texture_range': {
            'variance': [30, 75],
            'edge_density': 'high',
            'pattern_complexity': 'high'
        },
        'severity_indicators': {
            'coverage_area': 'variable',
            'inflammation_level': 'high',
            'skin_damage': 'moderate-severe'
        },
        'description': 'Mite infestation causing severe itching and burrow formation'
    },
    
    'Wound': {
        'visual_characteristics': {
            'color_indicators': ['red', 'bloody', 'raw', 'tissue-exposed'],
            'texture_indicators': ['open', 'bleeding', 'moist', 'granulating'],
            'pattern_indicators': ['defined_edges', 'depth_visible', 'tissue_layers', 'acute'],
            'discharge_indicators': ['blood', 'serum', 'exudate', 'tissue_fluid']
        },
        'color_range': {
            'red_range': [150, 255],
            'green_range': [20, 100],
            'blue_range': [20, 100],
            'average_brightness': 'very-high-red'
        },
        'texture_range': {
            'variance': [50, 150],
            'edge_density': 'very-high',
            'pattern_complexity': 'very-high'
        },
        'severity_indicators': {
            'coverage_area': 'localized',
            'inflammation_level': 'high',
            'tissue_damage': 'severe'
        },
        'description': 'Open wound with tissue exposure requiring immediate care'
    },
    
    'Dry Skin': {
        'visual_characteristics': {
            'color_indicators': ['normal', 'dull', 'flaky', 'whitened'],
            'texture_indicators': ['scaling', 'flaking', 'rough', 'desiccated'],
            'pattern_indicators': ['distributed', 'general_appearance', 'no_focal_lesions', 'coat_quality'],
            'hair_indicators': ['dull_coat', 'brittle', 'poor_quality']
        },
        'color_range': {
            'red_range': [80, 140],
            'green_range': [80, 140],
            'blue_range': [80, 140],
            'average_brightness': 'medium-low'
        },
        'texture_range': {
            'variance': [10, 30],
            'edge_density': 'low-medium',
            'pattern_complexity': 'low'
        },
        'severity_indicators': {
            'coverage_area': 'generalized',
            'inflammation_level': 'low',
            'skin_damage': 'minimal'
        },
        'description': 'Lack of skin moisture causing scaling and poor coat quality'
    }
}

def analyze_image_features(image_array):
    """
    Analyze image for disease-specific visual features
    Returns feature dictionary for matching
    """
    try:
        # Get color channels
        red = image_array[:, :, 0]
        green = image_array[:, :, 1]
        blue = image_array[:, :, 2]
        
        # Calculate statistics
        avg_red = red.mean()
        avg_green = green.mean()
        avg_blue = blue.mean()
        
        # Texture analysis (standard deviation)
        texture_var = np.std(image_array)
        
        # Edge detection (high variation in pixel values indicates edges/lesions)
        diff_red = np.diff(red, axis=0).std()
        diff_green = np.diff(green, axis=0).std()
        diff_blue = np.diff(blue, axis=0).std()
        edge_density = (diff_red + diff_green + diff_blue) / 3
        
        # Color balance (how much red vs green vs blue)
        total_color = avg_red + avg_green + avg_blue
        red_ratio = avg_red / total_color if total_color > 0 else 0
        green_ratio = avg_green / total_color if total_color > 0 else 0
        blue_ratio = avg_blue / total_color if total_color > 0 else 0
        
        # Saturation (how vivid the colors are)
        saturation = max(red_ratio, green_ratio, blue_ratio) - min(red_ratio, green_ratio, blue_ratio)
        
        # Brightness
        brightness = (avg_red + avg_green + avg_blue) / 3
        
        return {
            'avg_red': avg_red,
            'avg_green': avg_green,
            'avg_blue': avg_blue,
            'red_ratio': red_ratio,
            'green_ratio': green_ratio,
            'blue_ratio': blue_ratio,
            'texture_variance': texture_var,
            'edge_density': edge_density,
            'saturation': saturation,
            'brightness': brightness,
            'red_dominant': avg_red > avg_green and avg_red > avg_blue,
            'green_dominant': avg_green > avg_red and avg_green > avg_blue,
            'blue_dominant': avg_blue > avg_red and avg_blue > avg_green,
            'high_texture': texture_var > 40,
            'low_texture': texture_var < 20,
            'pale_appearance': brightness < 100,
            'yellow_appearance': avg_red > 100 and avg_green > 100 and avg_blue < 100,
            'red_appearance': avg_red > 130 and avg_red > avg_green + 20,
        }
    except Exception as e:
        return {}

def predict_disease_from_image_enhanced(image_array, features):
    """
    Enhanced disease prediction using feature matching
    Analyzes visual characteristics and matches to disease database
    """
    try:
        import numpy as np
        
        # Score each disease based on feature matching
        disease_scores = {}
        
        for disease_name, disease_data in DISEASE_IMAGE_DATASET.items():
            score = 0
            matches = 0
            
            # Check color ranges
            color_range = disease_data['color_range']
            if (color_range['red_range'][0] <= features['avg_red'] <= color_range['red_range'][1]):
                score += 3
                matches += 1
            if (color_range['green_range'][0] <= features['avg_green'] <= color_range['green_range'][1]):
                score += 3
                matches += 1
            if (color_range['blue_range'][0] <= features['avg_blue'] <= color_range['blue_range'][1]):
                score += 3
                matches += 1
            
            # Check texture range
            texture_range = disease_data['texture_range']
            if (texture_range['variance'][0] <= features['texture_variance'] <= texture_range['variance'][1]):
                score += 5
                matches += 1
            
            # Check specific color patterns
            if features['red_dominant'] and disease_data['color_range']['red_range'][0] > 120:
                score += 2
            if features['pale_appearance'] and disease_name in ['Anemia', 'Jaundice']:
                score += 5
            if features['yellow_appearance'] and disease_name == 'Jaundice':
                score += 10
            
            # Check texture patterns
            if features['high_texture'] and texture_range['variance'][1] > 40:
                score += 3
            if features['low_texture'] and texture_range['variance'][0] < 25:
                score += 3
            
            # Check edge density (indicates lesions/damage)
            if features['edge_density'] > 5 and texture_range['edge_density'] == 'high':
                score += 3
            
            if matches > 0 or score > 0:
                disease_scores[disease_name] = score
        
        # Return top 3 predictions
        if disease_scores:
            sorted_diseases = sorted(disease_scores.items(), key=lambda x: x[1], reverse=True)
            top_prediction = sorted_diseases[0][0] if sorted_diseases else 'Skin Infection'
            return top_prediction, sorted_diseases[:3]
        
        return 'Skin Infection', []

    except Exception as e:
        return 'Skin Infection', []
