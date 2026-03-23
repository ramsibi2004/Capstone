# Quick Start Guide - Animal Disease Prediction System

## 🚀 Start Here

### Step 1: Start the Application
```bash
cd C:\Users\hp\Downloads\praveen-main\praveen-main
C:\Users\hp\Downloads\praveen-main\.venv\Scripts\python.exe AnimalDisease.py
```

You should see:
```
✅ Model and Dataset Loaded Successfully
 * Running on http://127.0.0.1:5000
```

### Step 2: Open in Browser
Go to: `http://127.0.0.1:5000`

---

## 👤 Login Options

### As Regular User
1. Click "Create one here" to register
2. Fill in details and create account
3. Login with your credentials

### As Admin
1. Click on email/password fields
2. **Email:** `admin@example.com`
3. **Password:** `admin123`
4. Click "Sign In"

---

## 📊 Admin Panel Access

After logging in as admin:
1. Look for "Admin" button in top-right navbar
2. Click it to go to Admin Dashboard
3. View all sections:
   - Currently Logged In Users
   - All Registered Users
   - System Statistics
   - Admin Actions

---

## 🔍 What You'll See in Admin Panel

### Currently Logged In Users
Shows WHO is logged in RIGHT NOW:
- Username
- Full Name
- Email
- Exact login time
- Status: Online

### All Registered Users
Shows EVERYONE who signed up:
- All usernames (with ADMIN badge if admin)
- Full names
- Emails
- When they registered
- If they're online or offline now

### Statistics
- Total Users count
- Online Now count
- Offline count
- Admin count

---

## 💡 Key Features

### For Users
- ✅ Register with email
- ✅ Login securely
- ✅ Predict diseases by symptoms
- ✅ Analyze images for disease detection
- ✅ Get treatment recommendations

### For Admin
- ✅ See who signed up
- ✅ See who's currently logged in
- ✅ See exact login times
- ✅ See user emails
- ✅ Monitor user activity

---

## 📁 Important Files

| File | Purpose |
|------|---------|
| AnimalDisease.py | Main application |
| templates/login.html | Login page |
| templates/register.html | Sign up page |
| templates/admin.html | Admin panel |
| templates/index.html | Main dashboard |
| users.json | Stores user accounts |
| active_sessions.json | Tracks who's logged in |

---

## ❌ Troubleshooting

**Q: Server won't start**
- A: Make sure venv is activated and Python is installed

**Q: Can't login as admin**
- A: Use email: `admin@example.com`, password: `admin123`

**Q: Admin panel not showing**
- A: Click "Admin" button in top navbar after login

**Q: Can't see login times**
- A: Refresh page or clear browser cache

---

## 📞 Need Help?

Read these files:
- `PROJECT_DOCUMENTATION.md` - Full project details
- `ADMIN_GUIDE.md` - Complete admin guide
- `README.md` - Project overview

---

**Status: ✅ Running on http://127.0.0.1:5000**

Enjoy! 🎉
