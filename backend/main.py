from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from graph_engine import FraudGraphEngine
from llm_explainer import GraphFraudLLM
import uvicorn

app = FastAPI(title="NeuroGraph Sentinel API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

graph_engine = FraudGraphEngine()
llm_agent = GraphFraudLLM()

@app.get("/")
def read_root():
    return {"status": "running"}

@app.post("/api/scan")
def trigger_graph_scan():
    # 1. Reset and Generate Data
    graph_engine.transactions = []
    graph_engine.G.clear()
    graph_engine.fraud_cluster_users = []
    
    graph_engine.generate_synthetic_data(normal_count=80, fraud_ring_size=6)
    graph_engine.build_graph()
    
    # 2. Detect
    anomalies = graph_engine.detect_fraud_ring()
    
    # 3. Agentic RAG / Explanation
    if anomalies:
        report = llm_agent.generate_fraud_report(anomalies[0])
    else:
        report = "Graph Topology appears normal. No localized sub-graphs breach degree centrality thresholds."
        
    # 4. Get Graph for frontend UI
    ui_graph = graph_engine.get_graph_data_for_ui()
    
    return {
        "status": "success",
        "anomalies_detected": len(anomalies),
        "anomalies": anomalies,
        "narrative_report": report,
        "graph_topology": ui_graph
    }

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
