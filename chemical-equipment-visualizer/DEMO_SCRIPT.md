# Demo Video Script (2-3 Minutes)

## Preparation
- [ ] Backend running on http://localhost:8000
- [ ] Web frontend running on http://localhost:3000
- [ ] Sample CSV file ready (`sample_data/sample_equipment_data.csv`)
- [ ] Screen recording software ready

## Script Timeline

### Introduction (0:00 - 0:20)
**Show:** Project title slide or README
**Say:** "Hi! This is the Chemical Equipment Parameter Visualizer - a hybrid web and desktop application for analyzing chemical equipment data. It features a React web interface, PyQt5 desktop application, and Django REST API backend."

### Web Application Demo (0:20 - 1:30)

#### Registration (0:20 - 0:35)
**Show:** Navigate to http://localhost:3000
**Action:** 
1. Click "Create Account"
2. Fill in registration form:
   - Username: demo_user
   - Email: demo@example.com
   - Password: Demo@123
3. Click "Sign Up"
**Say:** "Let's start by creating an account. The application has built-in authentication for secure data management."

#### Upload Data (0:35 - 0:50)
**Show:** Dashboard after login
**Action:**
1. Click "Choose CSV File"
2. Select `sample_equipment_data.csv`
3. Wait for upload confirmation
**Say:** "Now I'll upload a sample CSV file containing chemical equipment data. The system automatically processes and analyzes the data."

#### View Analytics (0:50 - 1:15)
**Show:** Dashboard with data
**Action:**
1. Point out summary statistics (Total Equipment, Averages)
2. Show pie chart (Equipment Type Distribution)
3. Show bar chart (Parameters Comparison)
4. Scroll through data table
**Say:** "The dashboard shows comprehensive analytics including summary statistics, equipment type distribution, parameter comparisons across all equipment, and a detailed data table."

#### Generate PDF (1:15 - 1:30)
**Show:** Dashboard
**Action:**
1. Click "Download PDF Report"
2. Save PDF
3. Briefly show PDF contents (optional)
**Say:** "I can generate a professional PDF report with all the analytics, which is great for documentation and sharing."

### Desktop Application Demo (1:30 - 2:30)

#### Launch Desktop App (1:30 - 1:45)
**Show:** Run desktop application
**Action:**
1. Show terminal: `cd frontend-desktop && python main.py`
2. Show login window
3. Login with same credentials
**Say:** "The same data is accessible through our PyQt5 desktop application. I'll login with the same account."

#### Desktop Features (1:45 - 2:20)
**Show:** Desktop application dashboard
**Action:**
1. Show the uploaded dataset in sidebar
2. Click to view data
3. Show matplotlib charts (pie and bar)
4. Show data table
5. Demonstrate PDF download
**Say:** "The desktop app provides the same powerful features - data visualization with matplotlib, detailed tables, and PDF report generation. All data is synchronized through the REST API."

#### Multiple Datasets (2:20 - 2:30)
**Show:** Sidebar with datasets
**Action:**
1. Upload another dataset (or show existing ones)
2. Click between datasets
**Say:** "The system maintains a history of your last 5 uploaded datasets for easy access and comparison."

### Conclusion (2:30 - 2:50)
**Show:** Both applications side by side (if possible)
**Say:** "This hybrid application demonstrates modern full-stack development with React, Django, and PyQt5. It includes authentication, data processing with Pandas, interactive visualizations, and PDF report generation. Perfect for chemical equipment data analysis!"

### Closing (2:50 - 3:00)
**Show:** GitHub repository or project structure
**Say:** "All code is available on GitHub with complete documentation and setup instructions. Thank you for watching!"

## Recording Tips

1. **Audio Quality**: Use a good microphone, speak clearly
2. **Screen Resolution**: Record at 1920x1080 for clarity
3. **Mouse Pointer**: Make it visible and move deliberately
4. **Pacing**: Don't rush, let viewers see each feature
5. **Highlights**: Use screen recording software to highlight clicks
6. **Background**: Close unnecessary applications/tabs
7. **Editing**: Trim any mistakes or dead air

## Pre-Recording Checklist

- [ ] Backend server running without errors
- [ ] Web frontend loaded and responsive
- [ ] Desktop app tested and working
- [ ] Sample CSV file in easy-to-find location
- [ ] Browser zoom at 100%
- [ ] Close unnecessary browser tabs
- [ ] Disable notifications
- [ ] Test audio levels
- [ ] Practice run-through once

## Post-Recording

- [ ] Review video for clarity
- [ ] Add title screen (optional)
- [ ] Add captions if needed
- [ ] Export in MP4 format
- [ ] Upload to Google Drive or YouTube
- [ ] Copy link for submission

## Alternative 2-Minute Version

If you need a shorter video:

1. **Skip** detailed registration - just show login
2. **Combine** web and desktop demos
3. **Focus** on key features: upload, charts, PDF
4. **Skip** dataset switching demonstration

## Troubleshooting During Recording

**If something breaks:**
1. Pause recording
2. Fix the issue
3. Resume or restart from last good section
4. Edit out the gap in post-production

**If upload is slow:**
- Use the pre-uploaded dataset from previous test
- Mention "uploading sample data" while it processes

**If charts don't render:**
- Refresh the page before starting
- Ensure matplotlib backend is working for desktop

Good luck with your demo! 🎬
