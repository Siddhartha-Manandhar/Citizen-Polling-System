# Visual Guide - Citizen Polling System

## 🏗️ Architecture Overview

```
┌─────────────────────────────────────────────────────────────┐
│                     USER INTERFACE LAYER                     │
│  ┌────────────┬────────────┬────────────┬────────────────┐  │
│  │   Login/   │   Polls    │  Leaders   │     Admin      │  │
│  │  Register  │    List    │   List     │   Dashboard    │  │
│  └────────────┴────────────┴────────────┴────────────────┘  │
│                     (HTML Templates + CSS)                   │
└─────────────────────────────────────────────────────────────┘
                              ↕
┌─────────────────────────────────────────────────────────────┐
│                    APPLICATION LAYER                         │
│  ┌────────────────────────────────────────────────────────┐ │
│  │              Django Views & URL Routing                 │ │
│  │  • Authentication  • Voting Logic  • Admin Controls    │ │
│  └────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────┘
                              ↕
┌─────────────────────────────────────────────────────────────┐
│                      DATA LAYER                              │
│  ┌──────────┬──────────┬──────────┬──────────┬──────────┐  │
│  │   User   │  Leader  │   Poll   │   Vote   │ Comment  │  │
│  │  Model   │  Model   │  Model   │  Model   │  Model   │  │
│  └──────────┴──────────┴──────────┴──────────┴──────────┘  │
│                    (Django ORM Models)                       │
└─────────────────────────────────────────────────────────────┘
                              ↕
┌─────────────────────────────────────────────────────────────┐
│                  PostgreSQL DATABASE                         │
└─────────────────────────────────────────────────────────────┘
```

## 📊 Database Relationships

```
┌──────────────┐
│     USER     │
│──────────────│      ┌──────────────┐
│ id (PK)      │◄─────│     VOTE     │
│ username     │ 1  * │──────────────│
│ password     │      │ id (PK)      │
│ name         │      │ user_id (FK) │──┐
│ province     │      │ poll_id (FK) │  │
│ city         │      │ option_id(FK)│  │
│ email        │      └──────────────┘  │
│ is_admin     │                        │
└──────────────┘      ┌──────────────┐  │
       │              │   COMMENT    │  │
       │ 1            │──────────────│  │
       └──────────────│ id (PK)      │  │
                  *   │ user_id (FK) │  │
                      │ poll_id (FK) │◄─┤
                      │ comment_text │  │
                      └──────────────┘  │
                                        │
┌──────────────┐                        │
│    LEADER    │      ┌──────────────┐  │
│──────────────│      │     POLL     │  │
│ id (PK)      │      │──────────────│  │
│ name         │      │ id (PK)      │◄─┘
│ party        │      │ title        │
│ bio          │      │ description  │
│ image_url    │      │ is_active    │
│ works        │      └──────────────┘
└──────────────┘             │ 1
                              │
                              │ *
                      ┌──────────────┐
                      │ POLL_OPTION  │
                      │──────────────│
                      │ id (PK)      │
                      │ poll_id (FK) │
                      │ option_text  │
                      └──────────────┘
```

## 🔐 User Flow Diagrams

### Registration & Login Flow
```
START
  │
  ├─► Visit Site
  │      │
  │      ├─► Has Account? ──NO──► Register ──► Fill Form ──► Create Account
  │      │                                                          │
  │      └─► YES                                                    │
  │                                                                 │
  └──────► Login ──► Enter Credentials ──► Authenticate ──────────┘
                                                  │
                                           Is Valid?
                                              /    \
                                           YES      NO
                                            │        │
                                     Access Home   Error Message
                                            │
                                        View Polls
```

### Voting Flow
```
User Logged In
       │
       ├─► View Polls List
       │        │
       │        ├─► Select Poll
       │        │        │
       │        │   Already Voted?
       │        │      /    \
       │        │    YES     NO
       │        │     │      │
       │        │  View     Select
       │        │ Results   Option
       │        │     │      │
       │        │     │   Submit
       │        │     │      │
       │        │     │  Save Vote
       │        │     │      │
       │        │     └──────┘
       │        │        │
       │        │   View Results
       │        │        │
       │        └────────┘
       │
       └─► Add Comment ──► Post ──► Display
```

### Admin Flow
```
Admin Login
     │
     ├─► Access Admin Dashboard
     │        │
     │        ├─► View Statistics
     │        │    • Total Polls
     │        │    • Total Votes
     │        │    • User Count
     │        │
     │        ├─► Manage Polls
     │        │    • Create New
     │        │    • Edit Existing
     │        │    • Activate/Deactivate
     │        │
     │        ├─► Manage Leaders
     │        │    • Add Leader
     │        │    • Edit Profile
     │        │    • Upload Image
     │        │
     │        └─► Monitor Activity
     │             • Recent Votes
     │             • Recent Comments
     │             • Popular Polls
     │
     └─► Django Admin Panel
              • Full Database Access
              • User Management
              • Bulk Operations
```

## 🎨 Page Structure

### Home Page (Polls List)
```
┌───────────────────────────────────────────────────────┐
│  🗳️ Citizen Polling | Polls | Leaders | Dashboard    │ User: John | Logout
├───────────────────────────────────────────────────────┤
│                                                       │
│              Active Polls                             │
│     Participate in ongoing polls and                  │
│          make your voice heard                        │
│                                                       │
│  ┌──────────────────┐  ┌──────────────────┐         │
│  │ Poll Title 1     │  │ Poll Title 2     │         │
│  │ ✓ Voted          │  │ 🟢 Active        │         │
│  ├──────────────────┤  ├──────────────────┤         │
│  │ Description...   │  │ Description...   │         │
│  │                  │  │                  │         │
│  │ 156 votes        │  │ 89 votes         │         │
│  │ 23 comments      │  │ 12 comments      │         │
│  │                  │  │                  │         │
│  │ [View Results]   │  │ [Vote Now]       │         │
│  └──────────────────┘  └──────────────────┘         │
│                                                       │
└───────────────────────────────────────────────────────┘
```

### Poll Detail Page
```
┌───────────────────────────────────────────────────────┐
│  Polls / Poll Title                                   │
├───────────────────────────────────────────────────────┤
│                                                       │
│  Should renewable energy subsidies be increased?      │
│  With climate change becoming increasingly urgent...  │
│  Created Dec 25, 2025 • 234 total votes              │
│                                                       │
│  ┌─────────────────────────────────────────────────┐ │
│  │ Poll Results                                     │ │
│  │ ✓ You voted for: Yes, significantly increase   │ │
│  ├─────────────────────────────────────────────────┤ │
│  │ Yes, significantly increase                     │ │
│  │ 125 votes (53.4%)                               │ │
│  │ ████████████████████████░░░░░░░░░░░            │ │
│  ├─────────────────────────────────────────────────┤ │
│  │ Yes, but only modest increases                  │ │
│  │ 67 votes (28.6%)                                │ │
│  │ ██████████████░░░░░░░░░░░░░░░░░░░              │ │
│  ├─────────────────────────────────────────────────┤ │
│  │ No, maintain current levels                     │ │
│  │ 28 votes (12.0%)                                │ │
│  │ ██████░░░░░░░░░░░░░░░░░░░░░░░░░                │ │
│  └─────────────────────────────────────────────────┘ │
│                                                       │
│  ┌─────────────────────────────────────────────────┐ │
│  │ Discussion (45 comments)                        │ │
│  ├─────────────────────────────────────────────────┤ │
│  │ Add Your Comment                                │ │
│  │ ┌─────────────────────────────────────────────┐ │ │
│  │ │ Share your thoughts...                      │ │ │
│  │ │                                             │ │ │
│  │ └─────────────────────────────────────────────┘ │ │
│  │ [Post Comment]                                  │ │
│  ├─────────────────────────────────────────────────┤ │
│  │ 💬 Sarah Johnson                                │ │
│  │    Toronto, Ontario • Dec 28, 2025 3:45 PM     │ │
│  │    Investing in renewable energy is essential   │ │
│  │    for our future...                            │ │
│  ├─────────────────────────────────────────────────┤ │
│  │ 💬 Michael Chen                                 │ │
│  │    Vancouver, BC • Dec 28, 2025 2:30 PM        │ │
│  │    While I support green energy, we need to...  │ │
│  └─────────────────────────────────────────────────┘ │
└───────────────────────────────────────────────────────┘
```

### Admin Dashboard
```
┌───────────────────────────────────────────────────────┐
│  Admin Dashboard                                      │
│  Manage polls, leaders, and monitor system activity   │
├───────────────────────────────────────────────────────┤
│  [➕ Create Poll] [👤 Add Leader] [📊 Manage Polls]  │
│                                                       │
│  ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐   │
│  │   45    │ │   234   │ │   189   │ │   567   │   │
│  │  Polls  │ │  Votes  │ │  Users  │ │Comments │   │
│  └─────────┘ └─────────┘ └─────────┘ └─────────┘   │
│                                                       │
│  Most Popular Polls                                   │
│  ┌─────────────────────────────────────────────────┐ │
│  │ • Renewable Energy Poll - 234 votes      [View] │ │
│  │ • Education Reform Poll - 189 votes      [View] │ │
│  │ • Healthcare Initiative - 156 votes      [View] │ │
│  └─────────────────────────────────────────────────┘ │
│                                                       │
│  Recent Activity                                      │
│  ┌─────────────────────────────────────────────────┐ │
│  │ John voted on "Renewable Energy" 5 min ago      │ │
│  │ Sarah commented on "Education Reform" 12 min ago│ │
│  │ Michael voted on "Healthcare" 18 min ago        │ │
│  └─────────────────────────────────────────────────┘ │
└───────────────────────────────────────────────────────┘
```

## 🗂️ File Organization

```
citizen_polling/
│
├── 📁 citizen_polling/          # Project Configuration
│   ├── settings.py             # ⚙️ All settings
│   ├── urls.py                 # 🔗 Main URL routing
│   ├── wsgi.py                 # 🌐 WSGI entry point
│   └── asgi.py                 # 🌐 ASGI entry point
│
├── 📁 polls/                    # Main Application
│   ├── models.py               # 📊 Database models (6 models)
│   ├── views.py                # 👁️ View functions (8 views)
│   ├── urls.py                 # 🔗 App URL routing
│   ├── forms.py                # 📝 Form definitions (2 forms)
│   ├── admin.py                # 🛠️ Admin customization
│   └── tests.py                # ✅ Unit tests
│
├── 📁 templates/                # HTML Templates
│   ├── base.html               # 🏗️ Base template
│   └── 📁 polls/
│       ├── login.html          # 🔐 Login page
│       ├── register.html       # 📋 Registration
│       ├── polls_list.html     # 📊 Polls list
│       ├── poll_detail.html    # 🗳️ Poll detail + voting
│       ├── leaders_list.html   # 👥 Leaders list
│       ├── leader_detail.html  # 👤 Leader profile
│       └── admin_dashboard.html# 📈 Admin dashboard
│
├── 📁 static/                   # Static Files
│   └── 📁 css/
│       └── style.css           # 🎨 Complete styling (500+ lines)
│
├── 📁 media/                    # User Uploads
│   └── 📁 leaders/             # 📸 Leader images
│
├── 📄 manage.py                # 🔧 Django management
├── 📄 requirements.txt         # 📦 Dependencies
├── 📄 README.md                # 📖 Full documentation
├── 📄 QUICKSTART.md            # ⚡ Quick setup
├── 📄 DJANGO_COMMANDS.md       # 💻 Command reference
├── 📄 SAMPLE_DATA.md           # 📊 Sample data
├── 📄 DEPLOYMENT.md            # 🚀 Deployment guide
├── 📄 PROJECT_SUMMARY.md       # 📋 Project overview
├── 📄 .env.example             # ⚙️ Environment template
├── 📄 .gitignore               # 🚫 Git ignore
├── 📄 setup.bat                # 🪟 Windows setup
└── 📄 setup.sh                 # 🐧 Linux/Mac setup
```

## 🎯 Feature Access Matrix

```
┌──────────────────────┬─────────────┬──────────────┐
│ Feature              │ Regular User│ Admin User   │
├──────────────────────┼─────────────┼──────────────┤
│ Register/Login       │ ✅          │ ✅           │
│ View Polls           │ ✅          │ ✅           │
│ Vote on Polls        │ ✅          │ ✅           │
│ View Results         │ ✅          │ ✅           │
│ Add Comments         │ ✅          │ ✅           │
│ View Leaders         │ ✅          │ ✅           │
│ Create Polls         │ ❌          │ ✅           │
│ Edit Polls           │ ❌          │ ✅           │
│ Add Leaders          │ ❌          │ ✅           │
│ Admin Dashboard      │ ❌          │ ✅           │
│ Django Admin Panel   │ ❌          │ ✅           │
│ Manage Users         │ ❌          │ ✅           │
│ View Statistics      │ ❌          │ ✅           │
│ Monitor Activity     │ ❌          │ ✅           │
└──────────────────────┴─────────────┴──────────────┘
```

## 🔄 Data Flow

### Voting Process
```
User Selects Option
        ↓
Form Submission (POST)
        ↓
View validates:
  - User logged in? ✓
  - Already voted? ✗
  - Valid option? ✓
        ↓
Create Vote object
  - user_id
  - poll_id
  - option_id
  - timestamp
        ↓
Save to Database
        ↓
Redirect to Results
        ↓
Display:
  - Vote counts
  - Percentages
  - Progress bars
```

### Comment Process
```
User Writes Comment
        ↓
Form Submission (POST)
        ↓
View validates:
  - User logged in? ✓
  - Valid text? ✓
        ↓
Create Comment object
  - user_id
  - poll_id
  - comment_text
  - timestamp
        ↓
Save to Database
        ↓
Refresh Page
        ↓
Display all comments
chronologically
```

## 📱 Responsive Design Breakpoints

```
Desktop (> 768px)
┌─────────────────────────────────┐
│  [Navbar with all links]        │
│  ┌─────┐ ┌─────┐ ┌─────┐       │
│  │Poll1│ │Poll2│ │Poll3│       │ 3-column grid
│  └─────┘ └─────┘ └─────┘       │
└─────────────────────────────────┘

Mobile (≤ 768px)
┌───────────────┐
│ [Hamburger]   │
│ ┌───────────┐ │
│ │   Poll1   │ │ Single column
│ └───────────┘ │
│ ┌───────────┐ │
│ │   Poll2   │ │
│ └───────────┘ │
└───────────────┘
```

## 🎨 Color Scheme

```
Primary Colors:
├─ Primary Blue:    #2563eb  ████ (Buttons, links)
├─ Primary Dark:    #1e40af  ████ (Hover states)
└─ Secondary Gray:  #64748b  ████ (Secondary elements)

Background Colors:
├─ Page Background: #f8fafc  ████ (Main background)
├─ Card Background: #ffffff  ████ (Cards, forms)
└─ Border Color:    #e2e8f0  ████ (Borders)

Status Colors:
├─ Success Green:   #10b981  ████ (Success messages)
├─ Warning Orange:  #f59e0b  ████ (Warnings)
└─ Danger Red:      #ef4444  ████ (Errors, logout)

Text Colors:
├─ Text Primary:    #1e293b  ████ (Main text)
└─ Text Secondary:  #64748b  ████ (Subtitles, meta)
```

---

**This visual guide provides a comprehensive overview of the Citizen Polling System architecture, user flows, and design!**
