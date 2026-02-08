import React, { useState, useEffect } from 'react';
import axios from 'axios';
import { Chart as ChartJS, ArcElement, CategoryScale, LinearScale, BarElement, LineElement, PointElement, Title, Tooltip, Legend } from 'chart.js';
import { Bar, Pie, Line } from 'react-chartjs-2';
import './Dashboard.css';

ChartJS.register(ArcElement, CategoryScale, LinearScale, BarElement, LineElement, PointElement, Title, Tooltip, Legend);

function Dashboard({ onLogout }) {
  const [datasets, setDatasets] = useState([]);
  const [selectedDataset, setSelectedDataset] = useState(null);
  const [equipmentData, setEquipmentData] = useState([]);
  const [uploadMessage, setUploadMessage] = useState('');
  const [loading, setLoading] = useState(false);
  const [user, setUser] = useState(null);

  useEffect(() => {
    const userData = JSON.parse(localStorage.getItem('user'));
    setUser(userData);
    fetchDatasets();
  }, []);

  const getAuthHeaders = () => {
    const token = localStorage.getItem('token');
    return {
      headers: {
        'Authorization': `Token ${token}`
      }
    };
  };

  const fetchDatasets = async () => {
    try {
      const response = await axios.get('http://localhost:8000/api/datasets/', getAuthHeaders());
      setDatasets(response.data);
      if (response.data.length > 0) {
        fetchDatasetDetail(response.data[0].id);
      }
    } catch (error) {
      console.error('Error fetching datasets:', error);
    }
  };

  const fetchDatasetDetail = async (datasetId) => {
    try {
      const response = await axios.get(`http://localhost:8000/api/datasets/${datasetId}/`, getAuthHeaders());
      setSelectedDataset(response.data);
      setEquipmentData(response.data.equipment_records || []);
    } catch (error) {
      console.error('Error fetching dataset detail:', error);
    }
  };

  const handleFileUpload = async (event) => {
    const file = event.target.files[0];
    if (!file) return;

    setLoading(true);
    setUploadMessage('');

    const formData = new FormData();
    formData.append('file', file);

    try {
      const response = await axios.post(
        'http://localhost:8000/api/datasets/upload/',
        formData,
        {
          headers: {
            'Authorization': `Token ${localStorage.getItem('token')}`,
            'Content-Type': 'multipart/form-data'
          }
        }
      );

      setUploadMessage('File uploaded successfully!');
      fetchDatasets();
      event.target.value = '';
    } catch (error) {
      setUploadMessage(error.response?.data?.error || 'Upload failed');
    } finally {
      setLoading(false);
    }
  };

  const handleDownloadPDF = async (datasetId) => {
    try {
      const response = await axios.get(
        `http://localhost:8000/api/datasets/${datasetId}/pdf/`,
        {
          ...getAuthHeaders(),
          responseType: 'blob'
        }
      );

      const url = window.URL.createObjectURL(new Blob([response.data]));
      const link = document.createElement('a');
      link.href = url;
      link.setAttribute('download', `equipment_report_${datasetId}.pdf`);
      document.body.appendChild(link);
      link.click();
      link.remove();
    } catch (error) {
      console.error('Error downloading PDF:', error);
      alert('Failed to download PDF report');
    }
  };

  const handleLogout = async () => {
    try {
      await axios.post('http://localhost:8000/api/auth/logout/', {}, getAuthHeaders());
    } catch (error) {
      console.error('Logout error:', error);
    } finally {
      onLogout();
    }
  };

  const getTypeDistributionData = () => {
    if (!selectedDataset) return null;

    return {
      labels: Object.keys(selectedDataset.equipment_types),
      datasets: [{
        label: 'Equipment Count',
        data: Object.values(selectedDataset.equipment_types),
        backgroundColor: [
          'rgba(255, 99, 132, 0.6)',
          'rgba(54, 162, 235, 0.6)',
          'rgba(255, 206, 86, 0.6)',
          'rgba(75, 192, 192, 0.6)',
          'rgba(153, 102, 255, 0.6)',
          'rgba(255, 159, 64, 0.6)',
          'rgba(199, 199, 199, 0.6)',
        ],
        borderColor: [
          'rgba(255, 99, 132, 1)',
          'rgba(54, 162, 235, 1)',
          'rgba(255, 206, 86, 1)',
          'rgba(75, 192, 192, 1)',
          'rgba(153, 102, 255, 1)',
          'rgba(255, 159, 64, 1)',
          'rgba(199, 199, 199, 1)',
        ],
        borderWidth: 2
      }]
    };
  };

  const getParametersComparisonData = () => {
    if (!equipmentData.length) return null;

    return {
      labels: equipmentData.map(eq => eq.equipment_name),
      datasets: [
        {
          label: 'Flowrate (L/min)',
          data: equipmentData.map(eq => eq.flowrate),
          backgroundColor: 'rgba(54, 162, 235, 0.6)',
          borderColor: 'rgba(54, 162, 235, 1)',
          borderWidth: 2
        },
        {
          label: 'Pressure (bar)',
          data: equipmentData.map(eq => eq.pressure),
          backgroundColor: 'rgba(255, 99, 132, 0.6)',
          borderColor: 'rgba(255, 99, 132, 1)',
          borderWidth: 2
        },
        {
          label: 'Temperature (°C)',
          data: equipmentData.map(eq => eq.temperature),
          backgroundColor: 'rgba(255, 206, 86, 0.6)',
          borderColor: 'rgba(255, 206, 86, 1)',
          borderWidth: 2
        }
      ]
    };
  };

  return (
    <div className="dashboard">
      <header className="dashboard-header">
        <div className="header-content">
          <h1>Chemical Equipment Visualizer</h1>
          <div className="header-actions">
            <span className="user-info">Welcome, {user?.username}!</span>
            <button onClick={handleLogout} className="logout-btn">Logout</button>
          </div>
        </div>
      </header>

      <div className="dashboard-content">
        <aside className="sidebar">
          <div className="upload-section">
            <h3>Upload Dataset</h3>
            <label htmlFor="file-upload" className="upload-btn">
              {loading ? 'Uploading...' : 'Choose CSV File'}
            </label>
            <input
              id="file-upload"
              type="file"
              accept=".csv"
              onChange={handleFileUpload}
              disabled={loading}
              style={{ display: 'none' }}
            />
            {uploadMessage && (
              <div className={uploadMessage.includes('success') ? 'success-msg' : 'error-msg'}>
                {uploadMessage}
              </div>
            )}
          </div>

          <div className="datasets-list">
            <h3>Recent Datasets ({datasets.length}/5)</h3>
            {datasets.map(dataset => (
              <div
                key={dataset.id}
                className={`dataset-item ${selectedDataset?.id === dataset.id ? 'active' : ''}`}
                onClick={() => fetchDatasetDetail(dataset.id)}
              >
                <div className="dataset-name">{dataset.filename}</div>
                <div className="dataset-info">
                  <span>{dataset.total_count} items</span>
                  <span>{new Date(dataset.uploaded_at).toLocaleDateString()}</span>
                </div>
              </div>
            ))}
            {datasets.length === 0 && (
              <p className="no-data">No datasets uploaded yet</p>
            )}
          </div>
        </aside>

        <main className="main-content">
          {selectedDataset ? (
            <>
              <div className="dataset-header">
                <h2>{selectedDataset.filename}</h2>
                <button
                  onClick={() => handleDownloadPDF(selectedDataset.id)}
                  className="pdf-btn"
                >
                  Download PDF Report
                </button>
              </div>

              <div className="stats-grid">
                <div className="stat-card">
                  <div className="stat-label">Total Equipment</div>
                  <div className="stat-value">{selectedDataset.total_count}</div>
                </div>
                <div className="stat-card">
                  <div className="stat-label">Avg Flowrate</div>
                  <div className="stat-value">{selectedDataset.avg_flowrate.toFixed(2)} <span>L/min</span></div>
                </div>
                <div className="stat-card">
                  <div className="stat-label">Avg Pressure</div>
                  <div className="stat-value">{selectedDataset.avg_pressure.toFixed(2)} <span>bar</span></div>
                </div>
                <div className="stat-card">
                  <div className="stat-label">Avg Temperature</div>
                  <div className="stat-value">{selectedDataset.avg_temperature.toFixed(2)} <span>°C</span></div>
                </div>
              </div>

              <div className="charts-grid">
                <div className="chart-container">
                  <h3>Equipment Type Distribution</h3>
                  {getTypeDistributionData() && (
                    <Pie data={getTypeDistributionData()} options={{ responsive: true, maintainAspectRatio: false }} />
                  )}
                </div>

                <div className="chart-container chart-wide">
                  <h3>Parameters Comparison</h3>
                  {getParametersComparisonData() && (
                    <Bar
                      data={getParametersComparisonData()}
                      options={{
                        responsive: true,
                        maintainAspectRatio: false,
                        plugins: {
                          legend: { position: 'top' }
                        },
                        scales: {
                          y: { beginAtZero: true }
                        }
                      }}
                    />
                  )}
                </div>
              </div>

              <div className="data-table-container">
                <h3>Equipment Details</h3>
                <div className="table-wrapper">
                  <table className="data-table">
                    <thead>
                      <tr>
                        <th>Equipment Name</th>
                        <th>Type</th>
                        <th>Flowrate (L/min)</th>
                        <th>Pressure (bar)</th>
                        <th>Temperature (°C)</th>
                      </tr>
                    </thead>
                    <tbody>
                      {equipmentData.map(equipment => (
                        <tr key={equipment.id}>
                          <td>{equipment.equipment_name}</td>
                          <td>{equipment.equipment_type}</td>
                          <td>{equipment.flowrate.toFixed(1)}</td>
                          <td>{equipment.pressure.toFixed(1)}</td>
                          <td>{equipment.temperature.toFixed(1)}</td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              </div>
            </>
          ) : (
            <div className="empty-state">
              <h2>No Dataset Selected</h2>
              <p>Upload a CSV file to get started with visualizing your equipment data</p>
            </div>
          )}
        </main>
      </div>
    </div>
  );
}

export default Dashboard;
