import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from flask import Flask, request, render_template, jsonify, redirect, url_for, flash, session
import pickle
import pandas as pd
import numpy as np
from PIL import Image
import io
import base64
import cv2
import warnings
from werkzeug.utils import secure_filename
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
import json
from functools import wraps
import login_history
from dotenv import load_dotenv

load_dotenv()
warnings.filterwarnings('ignore')

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'your-secret-key-change-this-in-production')
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# User database file
USER_DB_FILE = os.path.join(os.path.dirname(__file__), 'users.json')
ACTIVE_SESSIONS_FILE = os.path.join(os.path.dirname(__file__), 'active_sessions.json')

def load_users():
    """Load users from JSON file"""
    if os.path.exists(USER_DB_FILE):
        try:
            with open(USER_DB_FILE, 'r') as f:
                return json.load(f)
        except Exception:
            return {}
    return {}

def save_users(users):
    """Save users to JSON file"""
    with open(USER_DB_FILE, 'w') as f:
        json.dump(users, f, indent=4)


def load_active_sessions():
    """Load active user sessions from file"""
    if os.path.exists(ACTIVE_SESSIONS_FILE):
        try:
            with open(ACTIVE_SESSIONS_FILE, 'r') as f:
                data = json.load(f)
                # Ensure we always return a dictionary, not a list
                if isinstance(data, list):
                    return {}
                return data if isinstance(data, dict) else {}
        except Exception:
            return {}
    return {}


def save_active_sessions(active_sessions):
    """Save active user sessions to file"""
    with open(ACTIVE_SESSIONS_FILE, 'w') as f:
        json.dump(active_sessions, f, indent=4)

def login_required(f):
    """Decorator to require login for routes"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user' not in session:
            flash('Please log in to access this page.', 'warning')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

# Load model and data (use script directory so relative runs work from project root)
DATA_DIR = os.path.dirname(__file__)
try:
    df_path = os.path.join(DATA_DIR, 'Animal_Disease_dataset.csv')
    df = pd.read_csv(df_path)

    model_path = os.path.join(DATA_DIR, 'random1.pkl')
    if os.path.exists(model_path):
        model = pickle.load(open(model_path, "rb"))
    else:
        model = None

    print(f"[OK] Model and Dataset Loaded Successfully (data from {df_path})")
except Exception as e:
    print(f"[!] Error loading model or dataset: {e}")
    # Provide safe fallbacks so web views don't raise NameError if files are missing
    df = pd.DataFrame(columns=['AnimalName', 'symptoms1', 'symptoms2', 'symptoms3', 'symptoms4', 'symptoms5', 'Contagious', 'Severity'])
    model = None

# ==================== COMPREHENSIVE DISEASE DATABASE ====================
DISEASE_DATABASE = {
    'Mange': {
        'symptoms': 'Intense itching, Hair loss, Skin irritation, Scabbing, Odor',
        'diet': ['Omega-3 supplements', 'Zinc-rich foods', 'Vitamin A sources', 'Immune support diet', 'Protein-rich meals'],
        'medicine': ['Miticides', 'Anti-parasitic treatment (Ivermectin)', 'Medicated shampoos', 'Topical creams', 'Anti-inflammatory drugs'],
        'precautions': ['Isolate affected animal', 'Regular bathing with medicated shampoo', 'Clean bedding daily', 'Avoid contact with other animals', 'Consult vet immediately'],
        'severity': 'High',
        'description': 'Parasitic skin disease causing severe itching and hair loss'
    },
    
    'Ringworm': {
        'symptoms': 'Hair loss, Red patches, Scaling, Circular lesions, Mild itching',
        'diet': ['Zinc supplements', 'Omega-3 rich diet', 'Immune boosting foods', 'Vitamin E sources', 'Balanced nutrition'],
        'medicine': ['Oral antifungals (Griseofulvin, Terbinafine)', 'Topical antifungal cream', 'Medicated baths', 'Itraconazole', 'Topical miconazole'],
        'precautions': ['Isolate infected animal', 'Disinfect environment weekly', 'Wash hands after handling', 'Regular vet checkups', 'Clean grooming tools'],
        'severity': 'Medium',
        'description': 'Fungal infection causing circular hair loss and scaling'
    },
    
    'Skin Infection': {
        'symptoms': 'Redness, Pustules, Discharge, Swelling, Pain',
        'diet': ['High-protein diet', 'Vitamin C rich foods', 'Omega-3 supplements', 'Easily digestible foods', 'Immune support'],
        'medicine': ['Antibiotic ointments (Neomycin, Bacitracin)', 'Oral antibiotics (Amoxicillin)', 'Anti-inflammatory creams', 'Pain relief medication', 'Antiseptic solutions'],
        'precautions': ['Keep area clean and dry', 'Apply antibiotic ointment daily', 'Prevent licking/scratching', 'Change bandages regularly', 'Monitor for worsening'],
        'severity': 'High',
        'description': 'Bacterial skin infection with inflammation and discharge'
    },
    
    'Fungal Infection': {
        'symptoms': 'Dry patches, Scaling, Discoloration, Hair loss, Dandruff',
        'diet': ['Antifungal supplements', 'Vitamin-rich foods', 'Protein sources', 'Immune boosting diet', 'Mineral supplements'],
        'medicine': ['Antifungal tablets (Terbinafine)', 'Topical antifungal cream', 'Ketoconazole shampoo', 'Itraconazole', 'Fluconazole'],
        'precautions': ['Maintain dry environment', 'Regular bathing with medicated shampoo', 'Disinfect bedding', 'Avoid humid conditions', 'Weekly vet checkups'],
        'severity': 'Medium',
        'description': 'Fungal infection causing scaling and hair damage'
    },
    
    'Eczema': {
        'symptoms': 'Itching, Dry skin, Redness, Inflammation, Scratching',
        'diet': ['Omega-3 supplements', 'Hypoallergenic diet', 'Vitamin E rich foods', 'Anti-inflammatory diet', 'Easily digestible meals'],
        'medicine': ['Topical hydrocortisone cream', 'Antihistamines', 'Corticosteroids', 'Moisturizing creams', 'Anti-itch medication'],
        'precautions': ['Identify and avoid allergens', 'Use hypoallergenic shampoo', 'Moisturize skin regularly', 'Keep environment clean', 'Stress reduction'],
        'severity': 'Medium',
        'description': 'Inflammatory skin condition causing itching and dryness'
    },
    
    'Mite Infestation': {
        'symptoms': 'Intense itching, Hair loss, Scabbing, Burrows, Skin damage',
        'diet': ['Omega-3 rich diet', 'Zinc supplements', 'Vitamin A sources', 'Immune boosting foods', 'High-protein meals'],
        'medicine': ['Ivermectin injections', 'Selamectin topical', 'Sulfur-based treatments', 'Antiparasitic dips', 'Secondary infection antibiotics'],
        'precautions': ['Isolate immediately', 'Weekly medicated baths', 'Clean bedding thoroughly', 'Multiple vet treatments', 'Prevent complications'],
        'severity': 'High',
        'description': 'Mite infestation causing severe itching and burrow formation'
    },
    
    'Bacterial Infection': {
        'symptoms': 'Pustules, Discharge, Redness, Swelling, Pain',
        'diet': ['High-protein diet', 'Vitamin C supplements', 'Zinc-rich foods', 'Anti-inflammatory diet', 'Immune support'],
        'medicine': ['Broad-spectrum antibiotics', 'Topical antibiotics', 'Anti-inflammatory agents', 'Pain relievers', 'Antiseptic washes'],
        'precautions': ['Keep wounds clean', 'Apply antibiotic ointment', 'Monitor for signs of sepsis', 'Complete antibiotic course', 'Regular vet visits'],
        'severity': 'High',
        'description': 'Bacterial infection with pustule formation'
    },
    
    'Dry Skin': {
        'symptoms': 'Scaling, Dandruff, Rough texture, Dull coat, Itching',
        'diet': ['Omega-3 supplements', 'Moisturizing foods', 'Fatty acid sources', 'Vitamin E rich foods', 'Protein sources'],
        'medicine': ['Moisturizing lotions', 'Hydrating shampoos', 'Topical oils', 'Vitamin A supplements', 'Dietary supplements'],
        'precautions': ['Increase water intake', 'Use humidifier', 'Moisturize skin daily', 'Avoid harsh shampoos', 'Regular grooming'],
        'severity': 'Low',
        'description': 'Lack of skin moisture causing scaling and poor coat quality'
    },

    'Canine Parvovirus': {
        'symptoms': 'Fever, Diarrhea, Vomiting, Weight loss, Dehydration',
        'diet': ['Bland chicken and rice', 'Bone broth', 'Probiotics', 'High-protein soft foods', 'Electrolyte water'],
        'medicine': ['Antiemetics (anti-vomiting)', 'IV fluids', 'Antibiotics', 'Electrolyte solutions', 'Pain relievers'],
        'precautions': ['Isolate infected dog immediately', 'Practice strict hygiene', 'Vaccinate other dogs', 'Disinfect environment', 'Monitor closely'],
        'severity': 'Critical',
        'description': 'Highly contagious viral disease affecting dogs'
    },

    'Rabies': {
        'symptoms': 'Fever, Aggression, Paralysis, Drooling, Hypersalivation',
        'diet': ['Liquidized food', 'Soft diet', 'Glucose solutions', 'Nutritional supplements'],
        'medicine': ['Post-exposure prophylaxis', 'Supportive care only', 'Pain management', 'Palliative treatment'],
        'precautions': ['Immediate veterinary attention REQUIRED', 'Report to health authorities', 'Avoid direct contact', 'Quarantine immediately'],
        'severity': 'Critical',
        'description': 'Fatal viral disease - requires immediate intervention'
    },

    'Histoplasmosis': {
        'symptoms': 'Fever, Difficulty breathing, Poor appetite, Weight loss, Eye changes',
        'diet': ['Antifungal supplements', 'High-protein diet', 'Vitamin supplements', 'Nutrient-rich foods'],
        'medicine': ['Itraconazole', 'Fluconazole', 'Amphotericin B', 'Respiratory support', 'Immune boosters'],
        'precautions': ['Avoid moldy environments', 'Improve ventilation', 'Regular vet checkups', 'Monitor breathing', 'Respiratory support'],
        'severity': 'High',
        'description': 'Fungal infection affecting respiratory system'
    },

    'Tuberculosis': {
        'symptoms': 'Coughing, Weight loss, Fever, Difficulty breathing, Lethargy',
        'diet': ['High-calorie nutritious diet', 'Liver supplements', 'Vitamin D foods', 'Iron-rich foods', 'Protein sources'],
        'medicine': ['Isoniazid', 'Rifampicin', 'Pyrazinamide', 'Ethambutol', 'Vitamin B6 supplements'],
        'precautions': ['Isolate from other animals', 'Extended treatment course', 'Regular monitoring', 'Avoid human contact', 'Proper ventilation'],
        'severity': 'Critical',
        'description': 'Bacterial infection affecting lungs and respiratory system'
    },

    'Pneumonia': {
        'symptoms': 'Fever, Cough, Difficulty breathing, Lethargy, Nasal discharge',
        'diet': ['Warm nutritious diet', 'Bone broth', 'Steamed vegetables', 'Immune boosting foods', 'Easy to digest proteins'],
        'medicine': ['Antibiotics (Amoxicillin, Azithromycin)', 'Cough suppressants', 'Anti-inflammatory agents', 'Supportive care', 'Oxygen if needed'],
        'precautions': ['Keep warm and humid environment', 'Monitor breathing closely', 'Elevate head while resting', 'Regular vet visits', 'Supportive care'],
        'severity': 'High',
        'description': 'Lung infection causing respiratory distress'
    },

    'Arthritis': {
        'symptoms': 'Joint stiffness, Lameness, Difficulty moving, Swelling, Pain',
        'diet': ['Glucosamine supplements', 'Omega-3 fatty acids', 'Anti-inflammatory foods', 'Cartilage support', 'Mineral supplements'],
        'medicine': ['NSAIDs (Carprofen)', 'Glucosamine/Chondroitin', 'Joint injections', 'Pain management', 'Physical therapy'],
        'precautions': ['Weight management', 'Low-impact exercise', 'Joint supplements', 'Comfortable bedding', 'Regular vet monitoring'],
        'severity': 'Medium',
        'description': 'Inflammatory joint disease causing pain and mobility issues'
    },

    'Diabetes': {
        'symptoms': 'Excessive thirst, Frequent urination, Weight loss, Lethargy, Poor appetite',
        'diet': ['Low-carb diet', 'High-fiber foods', 'Portion control', 'Quality proteins', 'Regulated feeding schedule'],
        'medicine': ['Insulin injections', 'Oral hypoglycemics', 'Regular monitoring', 'Dietary management'],
        'precautions': ['Blood glucose monitoring', 'Consistent meal times', 'Exercise regularly', 'Weight management', 'Monthly vet checkups'],
        'severity': 'High',
        'description': 'Metabolic disorder affecting blood glucose regulation'
    },

    'Anemia': {
        'symptoms': 'Pale gums, Lethargy, Weakness, Shortness of breath, Poor appetite',
        'diet': ['Iron-rich foods', 'Red meat', 'Liver', 'Spinach', 'B12 sources'],
        'medicine': ['Iron supplements', 'B12 injections', 'Folic acid', 'Blood transfusion if needed', 'Supportive care'],
        'precautions': ['Iron-rich diet', 'Regular blood tests', 'Monitor energy levels', 'Avoid strenuous activity', 'Vet supervision'],
        'severity': 'High',
        'description': 'Reduced red blood cell count leading to oxygen deficiency'
    },
}

def get_disease_info(disease):
    """Get disease information with fuzzy matching"""
    # Direct match
    if disease in DISEASE_DATABASE:
        return DISEASE_DATABASE[disease]
    
    # Try case-insensitive match
    disease_lower = disease.lower()
    for db_disease, info in DISEASE_DATABASE.items():
        if disease_lower == db_disease.lower():
            return info
    
    # Try partial match
    for db_disease, info in DISEASE_DATABASE.items():
        if disease_lower in db_disease.lower() or db_disease.lower() in disease_lower:
            return info
    
    # Return detailed generic response if not found
    return {
        'symptoms': f'Consult veterinarian - Disease: {disease}',
        'diet': ['Balanced nutrition', 'Consult veterinary nutritionist', 'High-quality proteins', 'Mineral supplements'],
        'medicine': ['Consult veterinarian for proper diagnosis', 'Professional treatment required'],
        'precautions': ['Veterinary consultation required'],
        'severity': 'Requires Professional Assessment',
        'description': f'Disease "{disease}" has been identified by the prediction system. This requires immediate professional veterinary consultation.'
    }

def allowed_file(filename):
    """Check if uploaded file is allowed"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# ==================== AUTHENTICATION ROUTES ====================

@app.route('/login', methods=['GET', 'POST'])
def login():
    """Login page"""
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        
        if not email or not password:
            flash('Please enter both email and password.', 'danger')
            return redirect(url_for('login'))
        
        users = load_users()
        
        # Find user by email
        user = None
        for username, user_data in users.items():
            if user_data.get('email') == email:
                user = dict(user_data)
                user['username'] = username
                break
        
        if user and check_password_hash(user['password'], password):
            session['user'] = {
                'username': user['username'],
                'email': user['email'],
                'full_name': user.get('full_name', user['username'])
            }

            active_sessions = load_active_sessions()
            login_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            active_sessions[user['username']] = {
                'email': user['email'],
                'full_name': user.get('full_name', user['username']),
                'login_time': login_time
            }
            save_active_sessions(active_sessions)
            
            # Add login to history
            login_history.add_login_record(
                user['username'],
                user['email'],
                user.get('full_name', user['username']),
                login_time,
                request.remote_addr
            )
            
            # Update active sessions with IP
            active_sessions[user['username']]['ip_address'] = request.remote_addr

            flash('Login successful!', 'success')
            return redirect(url_for('home'))
        else:
            flash('Invalid email or password.', 'danger')
    
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    """Registration page"""
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')
        full_name = request.form.get('full_name')
        
        if not all([username, email, password, confirm_password]):
            flash('Please fill in all required fields.', 'danger')
            return redirect(url_for('register'))
        
        if password != confirm_password:
            flash('Passwords do not match.', 'danger')
            return redirect(url_for('register'))
        
        if len(password) < 6:
            flash('Password must be at least 6 characters long.', 'danger')
            return redirect(url_for('register'))
        
        users = load_users()
        
        # Check if username or email already exists
        for existing_user, user_data in users.items():
            if existing_user == username:
                flash('Username already exists.', 'danger')
                return redirect(url_for('register'))
            if user_data.get('email') == email:
                flash('Email already registered.', 'danger')
                return redirect(url_for('register'))
        
        # Create new user
        users[username] = {
            'email': email,
            'password': generate_password_hash(password),
            'full_name': full_name or username,
            'created_at': datetime.now().isoformat()
        }
        
        save_users(users)
        flash('Registration successful! Please log in.', 'success')
        return redirect(url_for('login'))
    
    return render_template('register.html')

@app.route('/logout')
@login_required
def logout():
    """Logout user"""
    username = session.get('user', {}).get('username')
    session.pop('user', None)

    active_sessions = load_active_sessions()
    if username in active_sessions:
        del active_sessions[username]
        save_active_sessions(active_sessions)
    
    # Add logout to history
    logout_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    login_history.add_logout_record(username, logout_time)

    flash('You have been logged out.', 'info')
    return redirect(url_for('login'))


@app.route('/admin_login', methods=['GET', 'POST'])
def admin_login_page():
    """Admin login page (no login required)"""
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        # Check admin credentials
        users = load_users()
        if username in users and username == 'admin':
            admin_user = users[username]
            if check_password_hash(admin_user['password'], password):
                # Set admin session
                session['user'] = {
                    'username': 'admin',
                    'email': admin_user['email'],
                    'full_name': admin_user.get('full_name', 'Administrator')
                }
                
                # Track login
                login_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                login_history.add_login_record(
                    'admin',
                    admin_user['email'],
                    admin_user.get('full_name', 'Administrator'),
                    login_time,
                    request.remote_addr
                )
                
                flash('Admin login successful!', 'success')
                return redirect(url_for('admin_dashboard'))
        
        flash('Invalid admin credentials.', 'danger')
    
    return render_template('admin_login.html')


@app.route('/admin', methods=['GET', 'POST'])
@login_required
def admin_dashboard():
    """Admin dashboard with all users and active sessions"""
    current_user = session.get('user', {}).get('username')
    if current_user != 'admin':
        flash('Admin access required.', 'danger')
        return redirect(url_for('home'))

    users = load_users()
    active_sessions = load_active_sessions()
    login_history_data = login_history.load_login_history()
    
    # Calculate statistics
    total_logins = sum(1 for r in login_history_data if r.get('action') == 'login')
    unique_users = set(r.get('username') for r in login_history_data if r.get('action') == 'login')
    
    # Get user login counts
    user_login_counts = {}
    for username in users.keys():
        user_login_counts[username] = login_history.get_user_login_count(username)
    
    return render_template('admin.html', 
        users=users, 
        active_sessions=active_sessions, 
        current_user=current_user,
        login_history=login_history_data[:20],  # Last 20 records
        total_logins=total_logins,
        unique_users=len(unique_users),
        user_login_counts=user_login_counts)


@app.route('/active-users')
@login_required
def active_users_page():
    """Page showing currently logged-in users"""
    active_users = load_active_sessions()
    login_history_data = login_history.load_login_history()
    return render_template('active_users.html', 
        active_users=active_users, 
        user=session.get('user'),
        login_history=login_history_data[:20])

# ==================== IMAGE ANALYSIS FUNCTION ===================="}
def analyze_skin_image(image_array):
    """Analyze skin image and extract disease indicators"""
    try:
        if len(image_array.shape) == 2:
            image_array = cv2.cvtColor(image_array, cv2.COLOR_GRAY2BGR)
        
        # Color analysis
        hsv = cv2.cvtColor(image_array, cv2.COLOR_BGR2HSV)
        
        # Extract color channels
        b, g, r = cv2.split(image_array)
        
        # Calculate statistics
        avg_r = np.mean(r)
        avg_g = np.mean(g)
        avg_b = np.mean(b)
        
        # Texture analysis
        gray = cv2.cvtColor(image_array, cv2.COLOR_BGR2GRAY)
        laplacian = cv2.Laplacian(gray, cv2.CV_64F)
        roughness = np.var(laplacian)
        
        # Edge detection
        edges = cv2.Canny(gray, 50, 150)
        edge_density = np.sum(edges > 0) / edges.size
        
        # Determine disease indicators based on color and texture
        indicators = {
            'red_intensity': avg_r,
            'green_intensity': avg_g,
            'blue_intensity': avg_b,
            'roughness': roughness,
            'edge_density': edge_density,
            'is_reddish': avg_r > (avg_g + 20),
            'is_pale': (avg_r + avg_g + avg_b) / 3 < 100,
            'has_lesions': roughness > 100 or edge_density > 0.15,
            'has_scaling': roughness > 50 and edge_density > 0.1,
        }
        
        return indicators
    
    except Exception as e:
        print(f"Error analyzing image: {e}")
        return None

def predict_disease_from_indicators(indicators):
    """Map visual indicators to likely symptoms"""
    if not indicators:
        return None
    
    # Determine disease from visual indicators
    if indicators['is_reddish'] and indicators['has_lesions']:
        return 'Skin Infection'
    
    elif indicators['has_scaling'] and not indicators['is_reddish']:
        return 'Ringworm'
    
    elif indicators['roughness'] > 150 and indicators['edge_density'] > 0.2:
        return 'Mange'
    
    elif indicators['has_scaling']:
        return 'Dry Skin'
    
    elif indicators['is_reddish']:
        return 'Eczema'
    
    else:
        return 'Fungal Infection'

@app.route("/")
@login_required
def home():
    animals = sorted(df['AnimalName'].unique().tolist())
    sym1 = sorted(df['symptoms1'].unique().tolist())
    sym2 = sorted(df['symptoms2'].unique().tolist())
    sym3 = sorted(df['symptoms3'].unique().tolist())
    sym4 = sorted(df['symptoms4'].unique().tolist())
    sym5 = sorted(df['symptoms5'].unique().tolist())
    
    return render_template("index.html", 
                         animals=animals, 
                         sym1=sym1, sym2=sym2, 
                         sym3=sym3, sym4=sym4, sym5=sym5,
                         user=session.get('user'),
                         is_admin=session.get('user', {}).get('username') == 'admin')

@app.route("/predict", methods=["POST"])
@login_required
def predict():
    try:
        animal = request.form.get("animal")
        sym1 = request.form.get("symptom1")
        sym2 = request.form.get("symptom2")
        sym3 = request.form.get("symptom3")
        sym4 = request.form.get("symptom4")
        sym5 = request.form.get("symptom5")
        
        # Validate inputs
        if not all([animal, sym1, sym2, sym3, sym4, sym5]):
            return jsonify({'error': 'Please select all fields', 'success': False}), 400

        # Ensure model is loaded
        if model is None:
            return jsonify({'success': False, 'error': 'Prediction model not loaded on server'}), 500
        
        # Make prediction with all required columns
        prediction = model.predict(pd.DataFrame(
            [[animal, sym1, sym2, sym3, sym4, sym5, 'Yes', 'High']],
            columns=['AnimalName', 'symptoms1', 'symptoms2', 'symptoms3', 'symptoms4', 'symptoms5', 'Contagious', 'Severity']
        ))
        
        disease = prediction[0]
        disease_info = get_disease_info(disease)
        
        return jsonify({
            'success': True,
            'disease': disease,
            'severity': disease_info.get('severity', 'Unknown'),
            'description': disease_info.get('description', 'N/A'),
            'symptoms': disease_info.get('symptoms', 'N/A'),
            'diet': disease_info.get('diet', []),
            'medicine': disease_info.get('medicine', []),
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        })
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route("/predict-image", methods=["POST"])
@login_required
def predict_image():
    try:
        if 'image' not in request.files:
            return jsonify({'success': False, 'error': 'No image provided'}), 400
        
        file = request.files['image']
        
        if file.filename == '':
            return jsonify({'success': False, 'error': 'No image selected'}), 400
        
        # Read image
        image = Image.open(io.BytesIO(file.read()))
        if image.mode != 'RGB':
            image = image.convert('RGB')
        
        # Convert to base64 for display
        img_io = io.BytesIO()
        image.save(img_io, 'PNG')
        img_io.seek(0)
        img_base64 = base64.b64encode(img_io.getvalue()).decode()
        
        # Analyze image
        img_array = np.array(image)
        img_array_bgr = cv2.cvtColor(img_array, cv2.COLOR_RGB2BGR)
        
        indicators = analyze_skin_image(img_array_bgr)
        predicted_disease = predict_disease_from_indicators(indicators)
        
        disease_info = DISEASE_DATABASE.get(predicted_disease, {
            'symptoms': 'Please consult a veterinarian',
            'diet': ['Balanced nutrition'],
            'medicine': ['Professional assessment needed'],
            'precautions': ['Veterinary consultation recommended'],
            'severity': 'Unknown',
            'description': 'Professional diagnosis needed'
        })
        
        return jsonify({
            'success': True,
            'image': f'data:image/png;base64,{img_base64}',
            'disease': predicted_disease,
            'severity': disease_info.get('severity', 'Unknown'),
            'description': disease_info.get('description', 'N/A'),
            'symptoms': disease_info.get('symptoms', 'N/A'),
            'diet': disease_info.get('diet', []),
            'medicine': disease_info.get('medicine', []),
            'precautions': disease_info.get('precautions', []),
            'filename': secure_filename(file.filename) if file.filename else 'uploaded_image',
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        })
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

def is_animal_image(image_array):
    """
    Detect if image contains an animal/skin
    Returns True if likely animal, False if likely not
    """
    try:
        if len(image_array.shape) == 2:
            image_array = cv2.cvtColor(image_array, cv2.COLOR_GRAY2BGR)
        
        # Analyze image properties
        r_channel = image_array[:, :, 0]
        g_channel = image_array[:, :, 1]
        b_channel = image_array[:, :, 2]
        
        # Check for flesh/skin-like colors
        avg_r = np.mean(r_channel)
        avg_g = np.mean(g_channel)
        avg_b = np.mean(b_channel)
        
        # Skin tones typically have R > G > B or R ≈ G > B
        # Check if it looks like skin/fur (warm colors)
        is_warm_toned = avg_r > 80 and avg_g > 60 and avg_b < avg_g
        
        # Check texture complexity (animals have texture)
        variance = np.var(image_array)
        has_texture = variance > 150
        
        # Check for extreme colors (very saturated or very desaturated = likely not animal)
        color_range = max(avg_r, avg_g, avg_b) - min(avg_r, avg_g, avg_b)
        is_reasonable_saturation = 10 < color_range < 200
        
        # Check brightness (not all white, not all black)
        avg_brightness = (avg_r + avg_g + avg_b) / 3
        is_reasonable_brightness = 30 < avg_brightness < 220
        
        # Decision logic
        is_animal = (is_warm_toned or has_texture) and is_reasonable_saturation and is_reasonable_brightness
        
        return is_animal
    except:
        return True  # Default to True if error

def predict_disease_from_image(image):
    """
    Predict disease from image using enhanced feature matching
    Analyzes color, texture, and edge patterns against disease dataset
    """
    try:
        # Convert to RGB if needed
        if image.mode != 'RGB':
            image = image.convert('RGB')
        
        # Convert image to numpy array
        img_array = np.array(image)
        
        # Check if this is actually an animal image
        if not is_animal_image(img_array):
            return {
                'error': 'Not an animal image',
                'message': 'This does not appear to be an animal or skin image. Please upload a photo of an animal.',
                'disease': 'Unknown'
            }
        
        # Resize for consistency
        img_resized = cv2.resize(img_array, (256, 256))
        
        # Extract features
        from enhanced_image_dataset import extract_all_image_features, compare_with_disease_profiles, ENHANCED_DISEASE_FEATURES
        
        features = extract_all_image_features(cv2.cvtColor(img_resized, cv2.COLOR_RGB2BGR))
        
        # Score against all diseases
        disease_scores = {}
        for disease_name in ENHANCED_DISEASE_FEATURES.keys():
            score = compare_with_disease_profiles(features, disease_name)
            disease_scores[disease_name] = score
        
        # Get top prediction with confidence
        if disease_scores:
            predicted_disease = max(disease_scores, key=lambda x: disease_scores[x])
            confidence = disease_scores[predicted_disease]
            
            # If confidence is too low, return error
            if confidence < 0.3:
                return {
                    'error': 'Low confidence',
                    'message': 'Unable to identify disease clearly. Confidence too low.',
                    'disease': 'Inconclusive'
                }
            
            return predicted_disease
        
        return 'Unable to detect'
    
    except Exception as e:
        print(f"Error in predict_disease_from_image: {e}")
        return {'error': str(e), 'disease': 'Error'}

if __name__ == "__main__":
    app.run(debug=True, host='0.0.0.0', port=5000)