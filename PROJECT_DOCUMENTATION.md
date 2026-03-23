# Animal Disease Prediction System - Project Documentation

## 🐾 Project Overview

The **Animal Disease Prediction System** is a comprehensive web application designed to predict and diagnose animal diseases based on:
- **Symptom Analysis** - Input multiple symptoms to identify potential diseases
- **Image Analysis** - Upload animal images for visual disease detection
- **Admin Management** - Track user registrations and active sessions

---

## 🎯 Key Features

### 1. **User Authentication System**
- **Registration** - Create new user accounts with email and password
- **Login** - Secure login with email verification
- **Session Management** - Track logged-in users with timestamps
- **Logout** - Secure logout functionality

### 2. **Disease Prediction**
- **Symptom-Based Detection** - Select symptoms to identify diseases
- **Image-Based Analysis** - Upload photos for visual disease detection
- **Comprehensive Database** - 20+ diseases with detailed information
- **Disease Information** - Symptoms, diet recommendations, medicines, precautions

### 3. **Admin Panel** - Full Features
- **User Management** - View all registered users
- **Active Sessions Monitoring** - See who is currently logged in
- **User Details** - Email, full name, registration date
- **Session Tracking** - Login time for each active session
- **System Statistics** - Total users, online users, offline users, admin count

### 4. **Supported Diseases**
Skin Diseases:
- Mange, Ringworm, Skin Infection, Fungal Infection, Eczema, Mite Infestation, Bacterial Infection, Dry Skin

Systemic Diseases:
- Canine Parvovirus, Rabies, Histoplasmosis, Tuberculosis, Pneumonia, Arthritis, Diabetes, Anemia

---

## 🚀 Getting Started

### Prerequisites
- Python 3.14.2+
- Virtual Environment (venv)
- Flask 3.1.2
- Pandas, NumPy, Scikit-learn

### Installation Steps

1. **Navigate to Project Directory**
   ```bash
   cd C:\Users\hp\Downloads\praveen-main\praveen-main
   ```

2. **Activate Virtual Environment**
   ```bash
   .\.venv\Scripts\Activate.ps1
   ```

3. **Run the Application**
   ```bash
   python AnimalDisease.py
   ```

4. **Access the Web Application**
   - Open browser: `http://127.0.0.1:5000`
   - The Flask server will start on port 5000

---

## 👤 Admin Account

**Admin Username:** `admin`
**Admin Email:** `admin@example.com`
**Admin Password:** `admin123`

### How to Access Admin Panel
1. Go to login page (`http://127.0.0.1:5000/login`)
2. Enter admin email and password
3. Click "Sign In"
4. After login, click the "Admin" button in the top navbar
5. View comprehensive admin dashboard with all user data

---

## 📊 Admin Panel Features

### Currently Logged In Users Table
Displays:
- Username
- Full Name
- Email Address
- Login Time (timestamp)
- Online Status

### All Registered Users Table
Displays:
- Username (with Admin badge if applicable)
- Full Name
- Email Address
- Account Created Date
- Current Status (Online/Offline)

### System Statistics Dashboard
Shows:
- **Total Users** - All registered accounts
- **Online Now** - Currently active sessions
- **Offline** - Users not logged in
- **Admin** - Administrator accounts

---

## 🔐 Security Features

- **Password Hashing** - Werkzeug security for password storage
- **Session Management** - Flask session tracking
- **Login Required Decorator** - Protected routes
- **Admin Authentication** - Role-based access control

---

## 📁 Project Structure

```
praveen-main/
├── AnimalDisease.py              # Main Flask application
├── templates/
│   ├── login.html                # Login page
│   ├── register.html             # Registration page
│   ├── index.html                # Main dashboard
│   ├── admin.html                # Admin panel
│   └── active_users.html         # Active sessions page
├── uploads/                       # User image uploads
├── users.json                     # User database
├── active_sessions.json          # Active session tracking
├── Animal_Disease_dataset.csv    # Disease dataset
└── random1.pkl                   # Trained ML model
```

---

## 🔄 User Flow

### Registration Flow
1. Click "Create one here" on login page
2. Fill in username, email, full name
3. Set password (min 6 characters)
4. Confirm password
5. Accept terms and conditions
6. Click "Create Account"

### Login Flow
1. Enter email address
2. Enter password
3. Click "Sign In"
4. Redirected to main dashboard
5. Can now use disease prediction features

### Admin Access Flow
1. Login as admin (admin@example.com / admin123)
2. Click "Admin" button in navbar
3. View all registered users
4. View currently logged-in users with timestamps
5. Monitor user activity and system statistics

---

## 🔬 Disease Prediction Process

### Symptom-Based Prediction
1. Navigate to main dashboard
2. Select an animal type
3. Select 5 symptoms from dropdowns
4. Click "Predict Disease"
5. View disease information:
   - Disease name
   - Severity level
   - Description
   - Recommended diet
   - Medicines
   - Precautions

### Image-Based Prediction
1. Navigate to "Image Analysis" tab
2. Upload animal/skin photo
3. System analyzes:
   - Color patterns
   - Texture features
   - Edge detection
   - Visual indicators
4. Provides disease diagnosis with recommendations

---

## 📊 Database Schema

### users.json Structure
```json
{
  "username": {
    "email": "user@example.com",
    "password": "hashed_password",
    "full_name": "User Name",
    "created_at": "2026-03-23T10:30:45"
  }
}
```

### active_sessions.json Structure
```json
{
  "username": {
    "email": "user@example.com",
    "full_name": "User Name",
    "login_time": "2026-03-23 10:30:45"
  }
}
```

---

## 🛠️ Technologies Used

- **Backend**: Flask 3.1.2
- **Frontend**: Bootstrap 5.1.3, Vanilla JavaScript
- **Database**: JSON (users.json, active_sessions.json)
- **ML Model**: Scikit-learn (Gradient Boosting - 82.86% accuracy)
- **Image Processing**: OpenCV, PIL
- **Data Analysis**: Pandas, NumPy
- **Security**: Werkzeug (password hashing)

---

## 📋 API Endpoints

| Route | Method | Description |
|-------|--------|-------------|
| `/` | GET | Main dashboard (protected) |
| `/login` | GET, POST | Login page |
| `/register` | GET, POST | Registration page |
| `/logout` | GET | Logout (protected) |
| `/admin` | GET | Admin panel (admin only) |
| `/active-users` | GET | Active sessions page |
| `/predict` | POST | Disease prediction (protected) |
| `/predict-image` | POST | Image-based prediction (protected) |

---

## 🐛 Troubleshooting

### Issue: Port 5000 already in use
**Solution**: Change port in `AnimalDisease.py`
```python
app.run(debug=True, host='0.0.0.0', port=5001)
```

### Issue: Model not loading
**Solution**: Ensure `random1.pkl` exists in project directory

### Issue: Database files missing
**Solution**: App will auto-create `users.json` and `active_sessions.json` on first run

---

## 📝 Usage Tips

1. **Admin monitoring** - Regularly check the Admin Panel for user activity
2. **User registration** - Each user gets a unique username and email
3. **Disease diagnosis** - For accurate results, provide all 5 symptoms
4. **Image uploads** - Upload clear animal/skin images for better detection

---

## 🔮 Future Enhancements

- [ ] Email notifications for admin
- [ ] User activity logs and export
- [ ] Advanced disease database with more details
- [ ] Multi-language support
- [ ] Mobile app version
- [ ] Real-time notifications
- [ ] Advanced analytics dashboard
- [ ] AI-powered recommendations

---

## 📧 Support

For issues or questions, ensure:
1. Flask server is running (`http://127.0.0.1:5000`)
2. All required packages are installed
3. Database files have proper permissions
4. Admin account credentials are correct

---

## 📅 Version Information

- **Project Version**: 1.0.0
- **Python Version**: 3.14.2
- **Flask Version**: 3.1.2
- **Last Updated**: March 23, 2026

---

**Happy Disease Prediction! 🐾**
