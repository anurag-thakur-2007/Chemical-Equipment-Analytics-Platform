import sys
import requests
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QPushButton, QLabel, QLineEdit, 
                             QFileDialog, QTableWidget, QTableWidgetItem, 
                             QMessageBox, QTabWidget, QScrollArea, QGroupBox,
                             QGridLayout, QStackedWidget)
from PyQt5.QtCore import Qt, QThread, pyqtSignal
from PyQt5.QtGui import QFont, QPalette, QColor


API_BASE_URL = "http://localhost:8000/api"


class LoginWindow(QWidget):
    login_successful = pyqtSignal(str, dict)
    
    def __init__(self):
        super().__init__()
        self.init_ui()
        
    def init_ui(self):
        self.setWindowTitle('Chemical Equipment Visualizer - Login')
        self.setFixedSize(400, 300)
        self.setStyleSheet("""
            QWidget {
                background-color: #f5f7fa;
            }
            QLabel {
                color: #333;
                font-size: 14px;
            }
            QLineEdit {
                padding: 10px;
                border: 2px solid #e0e0e0;
                border-radius: 5px;
                font-size: 14px;
            }
            QLineEdit:focus {
                border-color: #667eea;
            }
            QPushButton {
                background-color: #667eea;
                color: white;
                border: none;
                padding: 12px;
                border-radius: 5px;
                font-size: 14px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #5568d3;
            }
        """)
        
        layout = QVBoxLayout()
        layout.setSpacing(15)
        layout.setContentsMargins(40, 40, 40, 40)
        
        # Title
        title = QLabel('Welcome Back!')
        title.setStyleSheet('font-size: 24px; font-weight: bold; color: #667eea;')
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)
        
        subtitle = QLabel('Sign in to access your equipment data')
        subtitle.setAlignment(Qt.AlignCenter)
        subtitle.setStyleSheet('color: #666; margin-bottom: 20px;')
        layout.addWidget(subtitle)
        
        # Username
        layout.addWidget(QLabel('Username:'))
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText('Enter your username')
        layout.addWidget(self.username_input)
        
        # Password
        layout.addWidget(QLabel('Password:'))
        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText('Enter your password')
        self.password_input.setEchoMode(QLineEdit.Password)
        layout.addWidget(self.password_input)
        
        # Login button
        login_btn = QPushButton('Sign In')
        login_btn.clicked.connect(self.login)
        layout.addWidget(login_btn)
        
        # Register button
        register_btn = QPushButton('Create Account')
        register_btn.setStyleSheet('background-color: #4CAF50;')
        register_btn.clicked.connect(self.show_register)
        layout.addWidget(register_btn)
        
        layout.addStretch()
        self.setLayout(layout)
        
    def login(self):
        username = self.username_input.text()
        password = self.password_input.text()
        
        if not username or not password:
            QMessageBox.warning(self, 'Error', 'Please enter both username and password')
            return
        
        try:
            response = requests.post(f'{API_BASE_URL}/auth/login/', 
                                   json={'username': username, 'password': password})
            
            if response.status_code == 200:
                data = response.json()
                self.login_successful.emit(data['token'], data['user'])
                self.close()
            else:
                QMessageBox.warning(self, 'Error', 'Invalid credentials')
        except Exception as e:
            QMessageBox.critical(self, 'Error', f'Login failed: {str(e)}')
    
    def show_register(self):
        self.register_window = RegisterWindow()
        self.register_window.registration_successful.connect(self.login_successful.emit)
        self.register_window.show()
        self.close()


class RegisterWindow(QWidget):
    registration_successful = pyqtSignal(str, dict)
    
    def __init__(self):
        super().__init__()
        self.init_ui()
        
    def init_ui(self):
        self.setWindowTitle('Chemical Equipment Visualizer - Register')
        self.setFixedSize(400, 400)
        self.setStyleSheet("""
            QWidget {
                background-color: #f5f7fa;
            }
            QLabel {
                color: #333;
                font-size: 14px;
            }
            QLineEdit {
                padding: 10px;
                border: 2px solid #e0e0e0;
                border-radius: 5px;
                font-size: 14px;
            }
            QLineEdit:focus {
                border-color: #667eea;
            }
            QPushButton {
                background-color: #667eea;
                color: white;
                border: none;
                padding: 12px;
                border-radius: 5px;
                font-size: 14px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #5568d3;
            }
        """)
        
        layout = QVBoxLayout()
        layout.setSpacing(15)
        layout.setContentsMargins(40, 40, 40, 40)
        
        # Title
        title = QLabel('Create Account')
        title.setStyleSheet('font-size: 24px; font-weight: bold; color: #667eea;')
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)
        
        subtitle = QLabel('Sign up to start visualizing equipment data')
        subtitle.setAlignment(Qt.AlignCenter)
        subtitle.setStyleSheet('color: #666; margin-bottom: 20px;')
        layout.addWidget(subtitle)
        
        # Username
        layout.addWidget(QLabel('Username:'))
        self.username_input = QLineEdit()
        layout.addWidget(self.username_input)
        
        # Email
        layout.addWidget(QLabel('Email:'))
        self.email_input = QLineEdit()
        layout.addWidget(self.email_input)
        
        # Password
        layout.addWidget(QLabel('Password:'))
        self.password_input = QLineEdit()
        self.password_input.setEchoMode(QLineEdit.Password)
        layout.addWidget(self.password_input)
        
        # Confirm Password
        layout.addWidget(QLabel('Confirm Password:'))
        self.confirm_password_input = QLineEdit()
        self.confirm_password_input.setEchoMode(QLineEdit.Password)
        layout.addWidget(self.confirm_password_input)
        
        # Register button
        register_btn = QPushButton('Sign Up')
        register_btn.clicked.connect(self.register)
        layout.addWidget(register_btn)
        
        layout.addStretch()
        self.setLayout(layout)
        
    def register(self):
        username = self.username_input.text()
        email = self.email_input.text()
        password = self.password_input.text()
        confirm_password = self.confirm_password_input.text()
        
        if not all([username, email, password, confirm_password]):
            QMessageBox.warning(self, 'Error', 'Please fill all fields')
            return
        
        if password != confirm_password:
            QMessageBox.warning(self, 'Error', 'Passwords do not match')
            return
        
        try:
            response = requests.post(f'{API_BASE_URL}/auth/register/', 
                                   json={'username': username, 'email': email, 'password': password})
            
            if response.status_code == 201:
                data = response.json()
                self.registration_successful.emit(data['token'], data['user'])
                self.close()
            else:
                error_msg = response.json().get('username', ['Registration failed'])[0]
                QMessageBox.warning(self, 'Error', error_msg)
        except Exception as e:
            QMessageBox.critical(self, 'Error', f'Registration failed: {str(e)}')


class ChartWidget(QWidget):
    def __init__(self, title=''):
        super().__init__()
        self.figure = Figure(figsize=(8, 6))
        self.canvas = FigureCanvas(self.figure)
        layout = QVBoxLayout()
        layout.addWidget(self.canvas)
        self.setLayout(layout)
        
    def plot_pie_chart(self, data, labels):
        self.figure.clear()
        ax = self.figure.add_subplot(111)
        ax.pie(data, labels=labels, autopct='%1.1f%%', startangle=90)
        ax.set_title('Equipment Type Distribution')
        self.canvas.draw()
        
    def plot_bar_chart(self, equipment_data):
        self.figure.clear()
        ax = self.figure.add_subplot(111)
        
        equipment_names = [eq['equipment_name'] for eq in equipment_data]
        flowrates = [eq['flowrate'] for eq in equipment_data]
        pressures = [eq['pressure'] for eq in equipment_data]
        temperatures = [eq['temperature'] for eq in equipment_data]
        
        x = range(len(equipment_names))
        width = 0.25
        
        ax.bar([i - width for i in x], flowrates, width, label='Flowrate', alpha=0.8)
        ax.bar(x, pressures, width, label='Pressure', alpha=0.8)
        ax.bar([i + width for i in x], temperatures, width, label='Temperature', alpha=0.8)
        
        ax.set_xlabel('Equipment')
        ax.set_ylabel('Values')
        ax.set_title('Parameters Comparison')
        ax.set_xticks(x)
        ax.set_xticklabels(equipment_names, rotation=45, ha='right')
        ax.legend()
        
        self.figure.tight_layout()
        self.canvas.draw()


class MainWindow(QMainWindow):
    def __init__(self, token, user):
        super().__init__()
        self.token = token
        self.user = user
        self.datasets = []
        self.current_dataset = None
        self.init_ui()
        self.load_datasets()
        
    def init_ui(self):
        self.setWindowTitle('Chemical Equipment Visualizer')
        self.setGeometry(100, 100, 1200, 800)
        
        # Set stylesheet
        self.setStyleSheet("""
            QMainWindow {
                background-color: #f5f7fa;
            }
            QPushButton {
                background-color: #667eea;
                color: white;
                border: none;
                padding: 10px 20px;
                border-radius: 5px;
                font-size: 14px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #5568d3;
            }
            QTableWidget {
                background-color: white;
                border: 1px solid #e0e0e0;
                border-radius: 5px;
            }
            QTableWidget::item {
                padding: 5px;
            }
            QLabel {
                color: #333;
            }
        """)
        
        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        main_layout = QVBoxLayout()
        
        # Header
        header = self.create_header()
        main_layout.addWidget(header)
        
        # Content area
        content_layout = QHBoxLayout()
        
        # Sidebar
        sidebar = self.create_sidebar()
        content_layout.addWidget(sidebar, 1)
        
        # Main content
        self.content_area = QStackedWidget()
        self.empty_state = self.create_empty_state()
        self.dataset_view = self.create_dataset_view()
        
        self.content_area.addWidget(self.empty_state)
        self.content_area.addWidget(self.dataset_view)
        
        content_layout.addWidget(self.content_area, 4)
        
        main_layout.addLayout(content_layout)
        central_widget.setLayout(main_layout)
        
    def create_header(self):
        header = QWidget()
        header.setStyleSheet('background-color: #667eea; padding: 15px;')
        header.setFixedHeight(70)
        
        layout = QHBoxLayout()
        
        title = QLabel('Chemical Equipment Visualizer')
        title.setStyleSheet('color: white; font-size: 24px; font-weight: bold;')
        layout.addWidget(title)
        
        layout.addStretch()
        
        user_label = QLabel(f'Welcome, {self.user["username"]}!')
        user_label.setStyleSheet('color: white; font-size: 16px;')
        layout.addWidget(user_label)
        
        logout_btn = QPushButton('Logout')
        logout_btn.setStyleSheet('background-color: rgba(255, 255, 255, 0.2); border: 2px solid white;')
        logout_btn.clicked.connect(self.logout)
        layout.addWidget(logout_btn)
        
        header.setLayout(layout)
        return header
        
    def create_sidebar(self):
        sidebar = QWidget()
        sidebar.setMaximumWidth(300)
        layout = QVBoxLayout()
        
        # Upload section
        upload_group = QGroupBox('Upload Dataset')
        upload_group.setStyleSheet('QGroupBox { background-color: white; border-radius: 5px; padding: 15px; }')
        upload_layout = QVBoxLayout()
        
        upload_btn = QPushButton('Choose CSV File')
        upload_btn.clicked.connect(self.upload_file)
        upload_layout.addWidget(upload_btn)
        
        upload_group.setLayout(upload_layout)
        layout.addWidget(upload_group)
        
        # Datasets list
        datasets_group = QGroupBox('Recent Datasets (0/5)')
        datasets_group.setStyleSheet('QGroupBox { background-color: white; border-radius: 5px; padding: 15px; }')
        datasets_layout = QVBoxLayout()
        
        self.datasets_scroll = QScrollArea()
        self.datasets_scroll.setWidgetResizable(True)
        self.datasets_container = QWidget()
        self.datasets_list_layout = QVBoxLayout()
        self.datasets_container.setLayout(self.datasets_list_layout)
        self.datasets_scroll.setWidget(self.datasets_container)
        
        datasets_layout.addWidget(self.datasets_scroll)
        datasets_group.setLayout(datasets_layout)
        self.datasets_group_title = datasets_group
        layout.addWidget(datasets_group)
        
        layout.addStretch()
        sidebar.setLayout(layout)
        return sidebar
        
    def create_empty_state(self):
        widget = QWidget()
        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignCenter)
        
        label = QLabel('No Dataset Selected')
        label.setStyleSheet('font-size: 24px; color: #666; font-weight: bold;')
        label.setAlignment(Qt.AlignCenter)
        layout.addWidget(label)
        
        sublabel = QLabel('Upload a CSV file to get started')
        sublabel.setStyleSheet('font-size: 16px; color: #999;')
        sublabel.setAlignment(Qt.AlignCenter)
        layout.addWidget(sublabel)
        
        widget.setLayout(layout)
        return widget
        
    def create_dataset_view(self):
        widget = QWidget()
        layout = QVBoxLayout()
        
        # Header
        header_layout = QHBoxLayout()
        self.dataset_title = QLabel('Dataset')
        self.dataset_title.setStyleSheet('font-size: 20px; font-weight: bold;')
        header_layout.addWidget(self.dataset_title)
        
        header_layout.addStretch()
        
        pdf_btn = QPushButton('Download PDF Report')
        pdf_btn.setStyleSheet('background-color: #4CAF50;')
        pdf_btn.clicked.connect(self.download_pdf)
        header_layout.addWidget(pdf_btn)
        
        layout.addLayout(header_layout)
        
        # Stats
        stats_widget = QWidget()
        stats_layout = QGridLayout()
        
        self.stat_count = self.create_stat_card('Total Equipment', '0')
        self.stat_flowrate = self.create_stat_card('Avg Flowrate', '0 L/min')
        self.stat_pressure = self.create_stat_card('Avg Pressure', '0 bar')
        self.stat_temperature = self.create_stat_card('Avg Temperature', '0 °C')
        
        stats_layout.addWidget(self.stat_count, 0, 0)
        stats_layout.addWidget(self.stat_flowrate, 0, 1)
        stats_layout.addWidget(self.stat_pressure, 0, 2)
        stats_layout.addWidget(self.stat_temperature, 0, 3)
        
        stats_widget.setLayout(stats_layout)
        layout.addWidget(stats_widget)
        
        # Charts
        charts_layout = QHBoxLayout()
        self.pie_chart = ChartWidget('Equipment Type Distribution')
        self.bar_chart = ChartWidget('Parameters Comparison')
        charts_layout.addWidget(self.pie_chart, 1)
        charts_layout.addWidget(self.bar_chart, 2)
        layout.addLayout(charts_layout)
        
        # Table
        table_label = QLabel('Equipment Details')
        table_label.setStyleSheet('font-size: 18px; font-weight: bold; margin-top: 20px;')
        layout.addWidget(table_label)
        
        self.data_table = QTableWidget()
        self.data_table.setColumnCount(5)
        self.data_table.setHorizontalHeaderLabels(['Equipment Name', 'Type', 'Flowrate', 'Pressure', 'Temperature'])
        self.data_table.horizontalHeader().setStretchLastSection(True)
        layout.addWidget(self.data_table)
        
        widget.setLayout(layout)
        return widget
        
    def create_stat_card(self, label, value):
        card = QWidget()
        card.setStyleSheet('background-color: #667eea; border-radius: 8px; padding: 15px;')
        card.setMinimumHeight(100)
        
        layout = QVBoxLayout()
        
        label_widget = QLabel(label)
        label_widget.setStyleSheet('color: white; font-size: 14px;')
        layout.addWidget(label_widget)
        
        value_widget = QLabel(value)
        value_widget.setStyleSheet('color: white; font-size: 28px; font-weight: bold;')
        value_widget.setObjectName('value')
        layout.addWidget(value_widget)
        
        card.setLayout(layout)
        return card
        
    def get_headers(self):
        return {'Authorization': f'Token {self.token}'}
        
    def load_datasets(self):
        try:
            response = requests.get(f'{API_BASE_URL}/datasets/', headers=self.get_headers())
            if response.status_code == 200:
                self.datasets = response.json()
                self.update_datasets_list()
                
                if self.datasets:
                    self.load_dataset(self.datasets[0]['id'])
        except Exception as e:
            QMessageBox.critical(self, 'Error', f'Failed to load datasets: {str(e)}')
            
    def update_datasets_list(self):
        # Clear existing items
        while self.datasets_list_layout.count():
            child = self.datasets_list_layout.takeAt(0)
            if child.widget():
                child.widget().deleteLater()
        
        # Update title
        self.datasets_group_title.setTitle(f'Recent Datasets ({len(self.datasets)}/5)')
        
        # Add datasets
        for dataset in self.datasets:
            item = QPushButton(dataset['filename'])
            item.setStyleSheet("""
                QPushButton {
                    background-color: #f8f9fa;
                    color: #333;
                    text-align: left;
                    padding: 10px;
                    border-radius: 5px;
                    border: 2px solid transparent;
                }
                QPushButton:hover {
                    background-color: #e9ecef;
                }
            """)
            item.clicked.connect(lambda checked, d=dataset['id']: self.load_dataset(d))
            self.datasets_list_layout.addWidget(item)
            
    def load_dataset(self, dataset_id):
        try:
            response = requests.get(f'{API_BASE_URL}/datasets/{dataset_id}/', headers=self.get_headers())
            if response.status_code == 200:
                self.current_dataset = response.json()
                self.display_dataset()
                self.content_area.setCurrentWidget(self.dataset_view)
        except Exception as e:
            QMessageBox.critical(self, 'Error', f'Failed to load dataset: {str(e)}')
            
    def display_dataset(self):
        if not self.current_dataset:
            return
            
        # Update title
        self.dataset_title.setText(self.current_dataset['filename'])
        
        # Update stats
        self.stat_count.findChild(QLabel, 'value').setText(str(self.current_dataset['total_count']))
        self.stat_flowrate.findChild(QLabel, 'value').setText(f"{self.current_dataset['avg_flowrate']:.2f} L/min")
        self.stat_pressure.findChild(QLabel, 'value').setText(f"{self.current_dataset['avg_pressure']:.2f} bar")
        self.stat_temperature.findChild(QLabel, 'value').setText(f"{self.current_dataset['avg_temperature']:.2f} °C")
        
        # Update pie chart
        types = list(self.current_dataset['equipment_types'].keys())
        counts = list(self.current_dataset['equipment_types'].values())
        self.pie_chart.plot_pie_chart(counts, types)
        
        # Update bar chart
        equipment_records = self.current_dataset.get('equipment_records', [])
        if equipment_records:
            self.bar_chart.plot_bar_chart(equipment_records)
        
        # Update table
        self.data_table.setRowCount(len(equipment_records))
        for i, equipment in enumerate(equipment_records):
            self.data_table.setItem(i, 0, QTableWidgetItem(equipment['equipment_name']))
            self.data_table.setItem(i, 1, QTableWidgetItem(equipment['equipment_type']))
            self.data_table.setItem(i, 2, QTableWidgetItem(f"{equipment['flowrate']:.1f}"))
            self.data_table.setItem(i, 3, QTableWidgetItem(f"{equipment['pressure']:.1f}"))
            self.data_table.setItem(i, 4, QTableWidgetItem(f"{equipment['temperature']:.1f}"))
            
    def upload_file(self):
        file_path, _ = QFileDialog.getOpenFileName(self, 'Select CSV File', '', 'CSV Files (*.csv)')
        
        if file_path:
            try:
                with open(file_path, 'rb') as f:
                    files = {'file': f}
                    response = requests.post(f'{API_BASE_URL}/datasets/upload/', 
                                           files=files, headers=self.get_headers())
                
                if response.status_code == 201:
                    QMessageBox.information(self, 'Success', 'File uploaded successfully!')
                    self.load_datasets()
                else:
                    error = response.json().get('error', 'Upload failed')
                    QMessageBox.warning(self, 'Error', error)
            except Exception as e:
                QMessageBox.critical(self, 'Error', f'Upload failed: {str(e)}')
                
    def download_pdf(self):
        if not self.current_dataset:
            return
            
        try:
            response = requests.get(f'{API_BASE_URL}/datasets/{self.current_dataset["id"]}/pdf/', 
                                  headers=self.get_headers())
            
            if response.status_code == 200:
                file_path, _ = QFileDialog.getSaveFileName(self, 'Save PDF Report', 
                                                          f'equipment_report_{self.current_dataset["id"]}.pdf',
                                                          'PDF Files (*.pdf)')
                if file_path:
                    with open(file_path, 'wb') as f:
                        f.write(response.content)
                    QMessageBox.information(self, 'Success', 'PDF downloaded successfully!')
            else:
                QMessageBox.warning(self, 'Error', 'Failed to download PDF')
        except Exception as e:
            QMessageBox.critical(self, 'Error', f'Download failed: {str(e)}')
            
    def logout(self):
        try:
            requests.post(f'{API_BASE_URL}/auth/logout/', headers=self.get_headers())
        except:
            pass
        self.close()
        self.login_window = LoginWindow()
        self.login_window.login_successful.connect(self.on_login_success)
        self.login_window.show()
        
    def on_login_success(self, token, user):
        self.token = token
        self.user = user
        main_window = MainWindow(token, user)
        main_window.show()


def main():
    app = QApplication(sys.argv)
    
    login_window = LoginWindow()
    
    def on_login(token, user):
        main_window = MainWindow(token, user)
        main_window.show()
    
    login_window.login_successful.connect(on_login)
    login_window.show()
    
    sys.exit(app.exec_())


if __name__ == '__main__':
    main()
