# Quick Start Guide

## Fastest Way to Get Started

### Option 1: Automated Setup (Recommended)

**Windows:**
```bash
setup.bat
```

**Linux/Mac:**
```bash
chmod +x setup.sh
./setup.sh
```

### Option 2: Manual Setup

#### 1. Backend Setup (Terminal 1)
```bash
cd backend
python -m venv venv

# Windows:
venv\Scripts\activate

# Linux/Mac:
source venv/bin/activate

pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser  # Optional: for admin access
python manage.py runserver
```

#### 2. Web Frontend (Terminal 2)
```bash
cd frontend-web
npm install
npm start
```

#### 3. Desktop Application (Terminal 3)
```bash
cd frontend-desktop
python -m venv venv

# Windows:
venv\Scripts\activate

# Linux/Mac:
source venv/bin/activate

pip install -r requirements.txt
python main.py
```

## First Time Usage

1. **Register Account**: 
   - Web: Visit http://localhost:3000 and click "Sign Up"
   - Desktop: Click "Create Account" button

2. **Upload Sample Data**:
   - Use the file: `sample_data/sample_equipment_data.csv`
   - Click "Choose CSV File" and select the sample file

3. **Explore Dashboard**:
   - View statistics, charts, and data tables
   - Download PDF reports
   - Upload more datasets (up to 5 stored)

## Accessing Different Interfaces

- **Web Application**: http://localhost:3000
- **Backend API**: http://localhost:8000/api
- **Admin Panel**: http://localhost:8000/admin (requires superuser)
- **Desktop App**: Run `python main.py` from frontend-desktop folder

## Default Test Account (Create During Setup)

When running `python manage.py createsuperuser`, you can create:
- Username: admin
- Email: admin@example.com
- Password: (your choice)

## Troubleshooting

**Backend won't start?**
- Check if port 8000 is available
- Ensure all dependencies are installed: `pip install -r requirements.txt`

**Web frontend errors?**
- Delete `node_modules` and run `npm install` again
- Check if port 3000 is available

**Desktop app crashes?**
- Ensure backend is running on port 8000
- Check PyQt5 is installed: `pip install PyQt5`

**CORS errors?**
- Backend should allow all origins in development mode by default
- If issues persist, check `backend/equipment_visualizer/settings.py`

## Video Demo Creation Tips

1. Start backend first, then web frontend
2. Show registration process
3. Upload sample CSV file
4. Demonstrate charts and statistics
5. Download a PDF report
6. Show desktop application with same data
7. Total demo time: 2-3 minutes

## Next Steps

- Read the full README.md for detailed information
- Explore the API endpoints at http://localhost:8000/api
- Customize the application to your needs
- Deploy to production (see README.md for deployment guide)
