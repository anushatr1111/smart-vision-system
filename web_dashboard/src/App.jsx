import { useState, useEffect } from 'react';
import axios from 'axios';
import { format } from 'date-fns';
import { Camera, Moon, Sun, Clock, Activity } from 'lucide-react';
import './App.css';

// ⚠️ CHANGE THIS if your backend is on a different IP
const API_URL = "http://localhost:8000"; 

function App() {
  const [logs, setLogs] = useState([]);
  const [loading, setLoading] = useState(true);

  const fetchLogs = async () => {
    try {
      const response = await axios.get(`${API_URL}/api/v1/logs`);
      setLogs(response.data);
      setLoading(false);
    } catch (error) {
      console.error("Error fetching logs:", error);
      setLoading(false);
    }
  };

  useEffect(() => {
    const loadLogs = async () => {
      await fetchLogs();
    };
    loadLogs();
  }, []);

  return (
    <div className="dashboard-container">
      {/* Navbar */}
      <nav className="navbar">
        <div className="logo">
          <Activity size={24} color="#00f2ff" />
          <span>SmartVision Dashboard</span>
        </div>
        <div className="status-badge">System Online</div>
      </nav>

      {/* Main Content */}
      <main className="main-content">
        <header className="page-header">
          <h1>Detection History</h1>
          <button onClick={fetchLogs} className="refresh-btn">Refresh Data</button>
        </header>

        {loading ? (
          <div className="loading">Loading neural logs...</div>
        ) : (
          <div className="logs-grid">
            {logs.map((log) => (
              <div key={log._id} className="log-card">
                
                {/* Image Section */}
                <div className="image-container">
                  {/* Show Thermal if Night, Original if Day */}
                  <img 
                    src={log.mode === 'night' 
                      ? `${API_URL}/${log.thermal_image_path}` 
                      : `${API_URL}/${log.original_image_path}`
                    } 
                    alt="Detection" 
                  />
                  <div className={`mode-badge ${log.mode}`}>
                    {log.mode === 'day' ? <Sun size={14}/> : <Moon size={14}/>}
                    {log.mode.toUpperCase()}
                  </div>
                </div>

                {/* Data Section */}
                <div className="card-body">
                  <div className="timestamp">
                    <Clock size={14} />
                    {format(new Date(log.timestamp), 'PPpp')}
                  </div>
                  
                  <div className="objects-list">
                    <h4>Detected Objects:</h4>
                    {log.objects_detected.length > 0 ? (
                      log.objects_detected.map((obj, idx) => (
                        <div key={idx} className="object-tag">
                          <span>{obj.object}</span>
                          <span className="confidence">{(obj.confidence * 100).toFixed(0)}%</span>
                        </div>
                      ))
                    ) : (
                      <span className="no-objects">No distinct objects found</span>
                    )}
                  </div>
                </div>
              </div>
            ))}
          </div>
        )}
      </main>
    </div>
  );
}

export default App;