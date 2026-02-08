# Chemical Equipment Parameter Visualizer

A hybrid web and desktop application for visualizing and analyzing chemical equipment data with comprehensive data analytics, interactive charts, and PDF report generation.

## 🌟 Features

- **Dual Interface**: Both Web (React) and Desktop (PyQt5) applications
- **CSV Upload**: Upload equipment data in CSV format
- **Data Analytics**: Automatic calculation of averages and statistics
- **Interactive Charts**: 
  - Equipment type distribution (Pie chart)
  - Parameters comparison (Bar chart)
  - Real-time data visualization
- **PDF Reports**: Generate detailed PDF reports with charts and tables
- **Authentication**: Secure user authentication system
- **History Management**: Store last 5 uploaded datasets per user
- **Responsive Design**: Beautiful and intuitive user interface

## 📋 Tech Stack

| Layer | Technology | Purpose |
|-------|-----------|---------|
| Frontend (Web) | React.js + Chart.js | Interactive web interface with charts |
| Frontend (Desktop) | PyQt5 + Matplotlib | Desktop application with native UI |
| Backend | Django + Django REST Framework | RESTful API backend |
| Data Processing | Pandas | CSV parsing and analytics |
| Database | SQLite | Store datasets and user data |
| PDF Generation | ReportLab | Generate professional PDF reports |
| Version Control | Git & GitHub | Source code management |

## 📁 Project Structure

```
chemical-equipment-visualizer/
│
├── backend/                          # Django Backend
│   ├── equipment_visualizer/         # Main Django project
│   │   ├── __init__.py
│   │   ├── settings.py              # Django settings
│   │   ├── urls.py                  # URL routing
│   │   ├── wsgi.py
│   │   └── asgi.py
│   │
│   ├── equipment_api/               # Django app for API
│   │   ├── migrations/
│   │   ├── __init__.py
│   │   ├── admin.py                # Admin panel configuration
│   │   ├── apps.py
│   │   ├── models.py               # Database models
│   │   ├── serializers.py          # REST serializers
│   │   ├── views.py                # API endpoints
│   │   ├── urls.py                 # API URL routing
│   │   └── tests.py
│   │
│   ├── manage.py                   # Django management script
│   └── requirements.txt            # Python dependencies
│
├── frontend-web/                    # React Web Application
│   ├── public/
│   │   └── index.html
│   │
│   ├── src/
│   │   ├── components/
│   │   │   ├── Login.js           # Login component
│   │   │   ├── Register.js        # Registration component
│   │   │   ├── Dashboard.js       # Main dashboard
│   │   │   └── Dashboard.css      # Dashboard styles
│   │   │
│   │   ├── App.js                 # Main app component
│   │   ├── App.css                # App styles
│   │   ├── index.js               # Entry point
│   │   └── index.css              # Global styles
│   │
│   └── package.json               # Node dependencies
│
├── frontend-desktop/                # PyQt5 Desktop Application
│   ├── main.py                     # Main desktop application
│   └── requirements.txt            # Python dependencies
│
├── sample_data/                     # Sample CSV files
│   └── sample_equipment_data.csv   # Test dataset
│
└── README.md                        # This file
```

## 🚀 Installation & Setup

### Prerequisites

- Python 3.8 or higher
- Node.js 14 or higher
- npm or yarn
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/chemical-equipment-visualizer.git
cd chemical-equipment-visualizer
```

### 2. Backend Setup (Django)

```bash
# Navigate to backend directory
cd backend

# Create virtual environment (recommended)
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py makemigrations
python manage.py migrate

# Create superuser (admin account)
python manage.py createsuperuser

# Run development server
python manage.py runserver
```

The backend will be available at `http://localhost:8000`

### 3. Frontend Web Setup (React)

Open a new terminal:

```bash
# Navigate to frontend-web directory
cd frontend-web

# Install dependencies
npm install

# Start development server
npm start
```

The web application will open automatically at `http://localhost:3000`

### 4. Frontend Desktop Setup (PyQt5)

Open a new terminal:

```bash
# Navigate to frontend-desktop directory
cd frontend-desktop

# Create virtual environment (if not using backend's venv)
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run desktop application
python main.py
```

## 📊 Sample Data

A sample CSV file is provided in the `sample_data` folder:

```
sample_data/sample_equipment_data.csv
```

### CSV Format

Your CSV file should have the following columns:

| Column Name | Data Type | Description |
|------------|-----------|-------------|
| Equipment Name | String | Name/ID of equipment |
| Type | String | Equipment type/category |
| Flowrate | Float | Flow rate in L/min |
| Pressure | Float | Pressure in bar |
| Temperature | Float | Temperature in °C |

Example:
```csv
Equipment Name,Type,Flowrate,Pressure,Temperature
Reactor-A1,Reactor,150.5,25.3,180.2
Heat Exchanger-B2,Heat Exchanger,200.0,15.8,120.5
```

## 🎯 Usage Guide

### Web Application

1. **Register/Login**: Create an account or login with existing credentials
2. **Upload CSV**: Click "Choose CSV File" and select your equipment data file
3. **View Dashboard**: Automatically displays:
   - Summary statistics (total count, averages)
   - Equipment type distribution pie chart
   - Parameters comparison bar chart
   - Detailed data table
4. **Download PDF**: Click "Download PDF Report" to generate a comprehensive report
5. **Dataset History**: Access up to 5 most recent uploads from the sidebar

### Desktop Application

1. **Login**: Enter your credentials (same as web app)
2. **Upload Data**: Click "Choose CSV File" to upload equipment data
3. **View Analytics**: Charts and tables update automatically
4. **Generate PDF**: Click "Download PDF Report" to save analysis
5. **Switch Datasets**: Click on any dataset in the sidebar to view its data

## 🔌 API Endpoints

### Authentication

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/auth/register/` | Register new user |
| POST | `/api/auth/login/` | Login user |
| POST | `/api/auth/logout/` | Logout user |

### Datasets

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/datasets/upload/` | Upload CSV file |
| GET | `/api/datasets/` | List all datasets (last 5) |
| GET | `/api/datasets/{id}/` | Get dataset details |
| DELETE | `/api/datasets/{id}/delete/` | Delete dataset |
| GET | `/api/datasets/{id}/pdf/` | Download PDF report |

### Dashboard

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/dashboard/stats/` | Get dashboard statistics |

## 🎨 Features Demonstration

### 1. Authentication System
- Secure user registration and login
- Token-based authentication
- Session management

### 2. CSV Processing
- Automatic validation of CSV format
- Data cleaning (removes null values)
- Real-time statistics calculation

### 3. Data Visualization
- **Pie Chart**: Shows distribution of equipment types
- **Bar Chart**: Compares flowrate, pressure, and temperature across equipment
- Interactive and responsive charts

### 4. PDF Report Generation
- Professional multi-page PDF reports
- Includes:
  - Dataset information
  - Summary statistics table
  - Equipment type distribution
  - Detailed equipment list
- Color-coded sections for easy reading

### 5. History Management
- Automatically stores last 5 datasets
- Quick access to previous uploads
- Prevents database overflow

## 🛠️ Development

### Running Tests

```bash
# Backend tests
cd backend
python manage.py test

# Frontend tests
cd frontend-web
npm test
```

### Building for Production

#### Web Application
```bash
cd frontend-web
npm run build
```

#### Backend
```bash
cd backend
python manage.py collectstatic
```

## 📝 Configuration

### Backend Configuration

Edit `backend/equipment_visualizer/settings.py`:

```python
# Change secret key for production
SECRET_KEY = 'your-secret-key-here'

# Disable debug in production
DEBUG = False

# Set allowed hosts
ALLOWED_HOSTS = ['yourdomain.com']

# Configure CORS
CORS_ALLOWED_ORIGINS = [
    'https://yourdomain.com',
]
```

### Frontend Configuration

Edit `frontend-web/package.json`:

```json
{
  "proxy": "http://your-backend-url:8000"
}
```

For desktop app, edit `frontend-desktop/main.py`:

```python
API_BASE_URL = "http://your-backend-url:8000/api"
```

## 🐛 Troubleshooting

### Common Issues

1. **CORS Errors**: Make sure backend CORS settings allow your frontend origin
2. **Port Already in Use**: Change port in Django settings or React package.json
3. **Database Locked**: Close all instances accessing the SQLite database
4. **Module Not Found**: Ensure all dependencies are installed via pip/npm

### Backend Logs

```bash
# View Django logs
python manage.py runserver --verbosity 3
```

### Frontend Logs

Check browser console (F12) for web app errors

## 📄 License

This project is created for educational purposes as part of an internship screening task.

## 👥 Contributing

This is a demonstration project. For any questions or suggestions, please open an issue.

## 📧 Support

For support or questions, please create an issue in the GitHub repository.

## 🎓 Learning Resources

- [Django Documentation](https://docs.djangoproject.com/)
- [React Documentation](https://react.dev/)
- [PyQt5 Documentation](https://www.riverbankcomputing.com/static/Docs/PyQt5/)
- [Chart.js Documentation](https://www.chartjs.org/docs/)
- [Pandas Documentation](https://pandas.pydata.org/docs/)

## ✅ Completed Features Checklist

- ✅ CSV Upload (Web & Desktop)
- ✅ Data Summary API
- ✅ Visualization with Chart.js (Web)
- ✅ Visualization with Matplotlib (Desktop)
- ✅ History Management (Last 5 datasets)
- ✅ PDF Report Generation
- ✅ Basic Authentication
- ✅ Sample CSV provided
- ✅ Complete project structure
- ✅ Documentation

## 🚀 Future Enhancements

- [ ] Data export to Excel
- [ ] Advanced filtering and search
- [ ] User dashboard analytics
- [ ] Email notifications
- [ ] Data comparison between datasets
- [ ] Mobile responsive improvements
- [ ] Dark mode theme
- [ ] Real-time collaboration features

---

**Built with ❤️ for Chemical Equipment Data Analysis**
