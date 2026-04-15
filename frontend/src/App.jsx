import React, { useState, useEffect, useRef } from 'react';
import ForceGraph2D from 'react-force-graph-2d';
import axios from 'axios';
import { ShieldAlert, Activity, Cpu, AlertTriangle } from 'lucide-react';
import './index.css';

function App() {
  const [graphData, setGraphData] = useState({ nodes: [], links: [] });
  const [report, setReport] = useState("Awaiting scan initialization...");
  const [loading, setLoading] = useState(false);
  const [stats, setStats] = useState({ anomalies: 0, nodes: 0, edges: 0 });
  const fgRef = useRef();

  const handleScan = async () => {
    setLoading(true);
    setReport("Engaging Graph Data Engineering Pipeline ... \nExecuting Louvain Community Detection ... \nTriggering Agentic RAG Explainer ...");
    
    try {
      const res = await axios.post('http://localhost:8000/api/scan');
      const data = res.data;
      
      const gData = {
        nodes: data.graph_topology.nodes,
        links: (data.graph_topology.links || data.graph_topology.edges || []).map(l => ({
          ...l,
          source: l.source,
          target: l.target
        }))
      };

      setGraphData(gData);
      setReport(data.narrative_report);
      setStats({
        anomalies: data.anomalies_detected,
        nodes: data.graph_topology.nodes.length,
        edges: data.graph_topology.links.length
      });

      // Zoom to fit bounds after render
      setTimeout(() => {
        fgRef.current.zoomToFit(400);
      }, 800);

    } catch (err) {
      setReport("API Error: Make sure FastAPI backend is running on port 8000.");
    } finally {
      setLoading(false);
    }
  };

  // Node visualization logic
  const getNodeColor = (node) => {
    if (node.label === "User") return "#3b82f6";
    if (node.label === "IP") return "#10b981";
    if (node.label === "Device") return "#8b5cf6";
    if (node.label === "Merchant") return "#f59e0b";
    return "#cbd5e1";
  };

  const getNodeSize = (node) => {
    if (node.label === "Device" || node.label === "Merchant") return 8;
    return 5;
  };

  return (
    <div className="dashboard">
      <div className="sidebar">
        <h1 className="header-title"><ShieldAlert size={32} color="#3b82f6"/> NeuroGraph Sentinel</h1>
        <p style={{color: 'var(--text-muted)'}}>Enterprise Fraud Ring Topology Scanner</p>
        
        <button className="btn" onClick={handleScan} disabled={loading}>
          {loading ? <><Activity className="animate-spin" /> Scanning Network...</> : <><Cpu /> Execute Graph Scan</>}
        </button>

        <div style={{display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '1rem', marginTop: '1rem'}}>
          <div className="stat-card">
            <div className="stat-label">Anomalies Detected</div>
            <div className={`stat-val ${stats.anomalies > 0 ? 'danger' : ''}`}>{stats.anomalies}</div>
          </div>
          <div className="stat-card">
            <div className="stat-label">Network Size</div>
            <div className="stat-val" style={{fontSize: '1.2rem', paddingTop: '0.4rem'}}>
              {stats.nodes} Nodes<br/>
              {stats.edges} Edges
            </div>
          </div>
        </div>

        <div style={{marginTop: '1rem'}}>
          <h3 style={{display: 'flex', alignItems: 'center', gap: '0.5rem', color: 'var(--text-main)'}}>
            <AlertTriangle size={20} color="#f59e0b" /> AI Risk Assessment Narrative
          </h3>
          <div className="report-box">
            {report}
          </div>
        </div>
      </div>

      <div className="graph-container">
        {graphData.nodes.length > 0 && (
          <ForceGraph2D
            ref={fgRef}
            graphData={graphData}
            nodeColor={getNodeColor}
            nodeVal={getNodeSize}
            nodeLabel={(node) => `${node.label}: ${node.id}`}
            linkColor={() => "rgba(255,255,255,0.2)"}
            backgroundColor="transparent"
            linkDirectionalArrowLength={3.5}
            linkDirectionalArrowRelPos={1}
            cooldownTicks={100}
          />
        )}
        {graphData.nodes.length === 0 && (
          <div style={{position: 'absolute', top: '50%', left: '50%', transform: 'translate(-50%, -50%)', color: 'rgba(255,255,255,0.3)', fontSize: '2rem', fontFamily: 'Outfit'}}>
            Awaiting Command Execution...
          </div>
        )}
      </div>
    </div>
  );
}

export default App;
