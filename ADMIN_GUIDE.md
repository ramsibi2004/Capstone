# Admin Panel Guide - Animal Disease Prediction System

## 🛡️ Admin Panel Overview

The Admin Panel is the control center for managing all users and monitoring system activity in the Animal Disease Prediction System.

---

## 🔐 Admin Access

### Credentials
- **Email**: `admin@example.com`
- **Password**: `admin123`
- **Username**: `admin`

### How to Access
1. Open `http://127.0.0.1:5000`
2. Click "Sign in here" if not on login page
3. Enter admin email: `admin@example.com`
4. Enter password: `admin123`
5. Click "Sign In"
6. After successful login, click "Admin" button in top navbar
7. You will be redirected to `/admin` (Admin Dashboard)

---

## 📊 Admin Dashboard Sections

### 1. Admin Header
- Displays "Admin Control Panel" title
- Shows logged-in admin username
- "Back to Home" button to return to main dashboard

### 2. Currently Logged In Users Section

**Table Columns:**
| Column | Description |
|--------|-------------|
| Username | Unique login identifier |
| Full Name | User's registered full name |
| Email Address | User's email with envelope icon |
| Login Time | Exact timestamp of login (YYYY-MM-DD HH:MM:SS) |
| Status | Green "Online" badge |

**Features:**
- Real-time session tracking
- Shows exact login timestamps
- Email addresses displayed with icons
- Online status indicator

**Example:**
```
Username: testuser
Full Name: Test User
Email: testuser@example.com
Login Time: 2026-03-23 14:30:45
Status: Online ●
```

### 3. All Registered Users Section

**Table Columns:**
| Column | Description |
|--------|-------------|
| Username | User identifier (ADMIN badge for admin) |
| Full Name | User's full name |
| Email Address | Email with icon |
| Account Created | Date of registration |
| Status | Online/Offline indicator |

**Features:**
- Comprehensive user list
- Admin identification with red badge
- Account creation dates tracked
- Online/Offline status color coding:
  - 🟢 Green = Currently Online
  - 🔵 Blue = Currently Offline

**Example:**
```
Username: admin [ADMIN]
Full Name: Administrator
Email: admin@example.com
Account Created: 2026-03-23
Status: Online ●
```

### 4. System Statistics Dashboard

Four statistics cards showing:

1. **Total Users** 
   - All registered accounts (purple gradient)
   - Includes admin and regular users

2. **Online Now** 
   - Currently active sessions (green gradient)
   - Users with active login sessions

3. **Offline** 
   - Yellow gradient card
   - Registered users not currently logged in
   - Calculated as: Total Users - Online Now

4. **Admin** 
   - Red gradient card
   - Always shows "1" (the admin account)

**Example Statistics:**
```
Total Users: 5
Online Now: 3
Offline: 2
Admin: 1
```

### 5. Admin Actions Section

**Available Actions:**
- **Go to Home** - Returns to main dashboard
- **Logout** - Logs out from admin account

---

## 👥 User Management

### Monitoring Users

#### View New Registrations
1. Go to Admin Panel
2. Check "All Registered Users" section
3. Find newly registered users by checking recent "Account Created" dates
4. Users appear in the table immediately after registration

#### Track Active Users
1. Check "Currently Logged In Users" section
2. Note the exact login time
3. Monitor user session duration
4. See which features users are accessing

#### Identify Admin Status
- Users with **[ADMIN]** badge are administrators
- Currently only one admin account exists
- Admin has access to all user data and system settings

### User Statistics

**Daily Monitoring:**
- Check total user count growth
- Monitor daily active users
- Track peak login times
- Identify user engagement patterns

**Weekly Analysis:**
- Compare online vs offline ratios
- Identify inactive accounts
- Track registration growth
- Monitor system usage trends

---

## 📈 Data Displayed in Admin Panel

### User Information Tracked
1. **Registration Data**
   - Email address
   - Full name
   - Username
   - Registration date

2. **Session Data**
   - Login timestamp (date & time)
   - Current online status
   - Email on login

3. **Account Status**
   - Active/Inactive status
   - Admin privileges
   - Last activity time

### Data Storage
- **users.json** - Stores all registered user data
- **active_sessions.json** - Tracks current login sessions
- Files auto-update when users register/login/logout

---

## 🔍 Common Admin Tasks

### Task 1: Check Who's Currently Online
```
1. Go to Admin Panel (/admin)
2. Look at "Currently Logged In Users" table
3. All users in this table are currently online
4. Note their login times
```

### Task 2: View All User Accounts
```
1. Go to Admin Panel (/admin)
2. Look at "All Registered Users" table
3. See complete list of all registered users
4. Check their account creation dates
```

### Task 3: Monitor User Growth
```
1. Note "Total Users" count on statistics dashboard
2. Check "Online Now" vs "Offline" distribution
3. Track growth by comparing with previous checks
```

### Task 4: Identify Peak Usage Times
```
1. Check "Currently Logged In Users" login times
2. Note which times have more logins
3. Identify peak activity hours
```

### Task 5: Verify User Email
```
1. Find user in "All Registered Users" table
2. Check email address in "Email Address" column
3. Verify email format and validity
```

---

## 🎨 Admin Panel Design Features

### Visual Elements
- **Gradient Background** - Purple to pink gradient background
- **Card Design** - White cards with shadows for content separation
- **Color Coding** - Green for online, blue for offline
- **Icons** - Font Awesome icons for visual guidance
- **Responsive** - Adapts to different screen sizes

### Navigation
- **Sticky Navbar** - Admin header stays visible while scrolling
- **Section Titles** - Clear titles with borders for each section
- **Icons** - Visual icons for each section (users-online, users, chart-bar, etc.)

---

## 💾 Data Management

### Accessing Raw Data
- **users.json** - Contains all registered users
- **active_sessions.json** - Contains current login sessions

### Data Structure
**users.json:**
```json
{
  "admin": {
    "email": "admin@example.com",
    "password": "hashed_password",
    "full_name": "Administrator",
    "created_at": "2026-03-20T10:00:00"
  },
  "testuser": {
    "email": "testuser@example.com",
    "password": "hashed_password",
    "full_name": "Test User",
    "created_at": "2026-03-23T11:30:00"
  }
}
```

**active_sessions.json:**
```json
{
  "admin": {
    "email": "admin@example.com",
    "full_name": "Administrator",
    "login_time": "2026-03-23 14:30:45"
  },
  "testuser": {
    "email": "testuser@example.com",
    "full_name": "Test User",
    "login_time": "2026-03-23 14:15:20"
  }
}
```

---

## 🔔 Notifications & Monitoring

### What to Monitor
1. **New Registrations** - Check for unusual patterns
2. **Login Patterns** - Track when users are active
3. **Session Duration** - Monitor how long users stay logged in
4. **User Growth** - Track account creation rate

### Red Flags
- ❌ Unusual login times
- ❌ Multiple accounts from same email
- ❌ Suspicious usernames
- ❌ Rapid account creation

---

## 🛠️ Troubleshooting Admin Issues

### Issue: Can't Access Admin Panel
**Solution:**
1. Verify you're logged in as admin
2. Check that username is "admin"
3. Ensure password is "admin123"
4. Click "Admin" button in navbar

### Issue: User Data Not Updating
**Solution:**
1. Refresh the page (F5)
2. Clear browser cache
3. Re-login to admin account
4. Check that JSON files exist

### Issue: Sessions Not Showing
**Solution:**
1. Ask users to login again
2. Check active_sessions.json exists
3. Verify Flask server is running
4. Check browser cookies are enabled

---

## 📋 Admin Responsibilities

### Daily Tasks
- ✅ Check currently logged-in users
- ✅ Monitor active sessions
- ✅ Review new registrations
- ✅ Monitor for suspicious activity

### Weekly Tasks
- ✅ Generate user statistics
- ✅ Analyze user engagement
- ✅ Review system performance
- ✅ Identify trends and patterns

### Security Tasks
- ✅ Keep admin credentials secure
- ✅ Monitor unusual login patterns
- ✅ Verify all user emails
- ✅ Maintain session integrity

---

## 🚀 Admin Panel Features Summary

| Feature | Status | Details |
|---------|--------|---------|
| View All Users | ✅ Active | Complete user list with details |
| View Active Sessions | ✅ Active | Real-time login tracking |
| User Email Display | ✅ Active | All user emails visible |
| Login Timestamps | ✅ Active | Exact login time for each session |
| System Statistics | ✅ Active | User counts and status distribution |
| Online/Offline Status | ✅ Active | Real-time user status indicators |
| Admin Identification | ✅ Active | Admin badge for identification |
| Account Creation Date | ✅ Active | Registration date tracking |

---

## 🎓 Best Practices

1. **Regular Monitoring** - Check admin panel daily
2. **Data Security** - Never share admin credentials
3. **Backup Data** - Keep copies of JSON files
4. **Track Growth** - Monitor user and session metrics
5. **Quick Response** - Address issues promptly
6. **Documentation** - Keep admin activity logs
7. **Privacy** - Protect user email addresses
8. **Updates** - Keep system software updated

---

## 📞 Admin Support

**Admin Panel URL:** `http://127.0.0.1:5000/admin`

**Requirements:**
- Must be logged in as admin
- Admin username: `admin`
- Admin email: `admin@example.com`
- Admin password: `admin123`

**Features Guaranteed:**
- ✅ Real-time user tracking
- ✅ Session monitoring
- ✅ User statistics
- ✅ Email visibility
- ✅ Login timestamp tracking

---

**Admin Panel Last Updated: March 23, 2026**
**Version: 1.0.0**

Happy Administrating! 🛡️
