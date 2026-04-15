# NeuroGraph Sentinel 🛡️
### Enterprise Fraud Ring Topology Scanner

NeuroGraph Sentinel is a high-performance, AI-driven fraud detection platform built for enterprise financial institutions. Rather than relying on traditional linear rules-based fraud detection, NeuroGraph Sentinel leverages **Graph Theory (NetworkX)** and **Generative AI (Groq Llama-3.3)** to detect coordinated "Fraud Rings." By analyzing the complex, multi-layered device and network topology of transactions, it autonomously detects account takeovers, sybil attacks, and device spoofing in real-time.

---

## 🚀 Key Features

* **3D Topological Visualization:** Utilizes `react-force-graph-3d` to render financial transaction networks in an interactive 3D WebGL space, allowing risk analysts to physically inspect fraudulent clusters.
* **Degree Centrality Heuristics:** Implements algorithmic graph analytics (`NetworkX`) to calculate anomaly scores based on node weight density (e.g., detecting multiple unrelated accounts logging in from the same biometric device or IP node).
* **AI Risk Narrative Generation:** Integrates natively with the Groq inference engine to translate raw geometric graph anomalies into human-readable risk reports, acting as an autonomous Copilot for human Underwriters.
* **Asynchronous FastAPI Engine:** The backend is built natively on FastAPI, ensuring non-blocking, sub-second execution speeds critical for high-frequency payment gateways.

---

## 🏗️ System Architecture

The project is structured into two decoupled, scalable microservices:

```text
neurograph_sentinel/
├── backend/                       # Async Python core
│   ├── main.py                    # FastAPI entry point. Routes topology payloads to the React UI.
│   ├── graph_engine.py            # Core analytical engine. Instantiates NetworkX directed graphs, builds IP-to-Account networks, and mathematically flags anomalies based on Degree Centrality.
│   ├── llm_explainer.py           # LLM Orchestrator. Consumes JSON graph anomalies and prompts Llama-3.3 (via Groq) to generate a detailed copilot risk narrative.
│   ├── requirements.txt           # Python dependencies (fastapi, networkx, groq, etc.)
│   └── venv/                      # Isolated virtual environment
└── frontend/                      # React SPA (Single Page Application)
    ├── package.json               # Node dependencies
    ├── src/
    │   ├── App.jsx                # Main Dashboard View. Manages frontend state, renders glassmorphism UI, and controls the 3D Force Graph coprocessor.
    │   ├── index.css              # Custom styling, dark-mode color palettes, and layout rules.
    │   └── main.jsx               # React DOM injection point.
```

---

## ⚙️ How to Run Locally

### 1. Boot up the Backend Pipeline
Open a terminal in the `backend/` directory:
```bash
# Activate the virtual environment
.\venv\Scripts\Activate.ps1

# Ensure you have your GROQ_API_KEY exported in your system variables
# Start the synchronous Uvicorn server on port 8000
python main.py
```

### 2. Boot up the React Dashboard
Open a new terminal in the `frontend/` directory:
```bash
# Install dependencies if you haven't already
npm install

# Start the Vite compiler on port 5173
npm run dev -- --port 5173
```
Visit `http://localhost:5173` to interact with the dashboard.

---

## 🔮 Future Advancements & Scalability

If this architecture were to be scaled into a Tier-1 production environment (like MasterCard or PayPal), the following structural advancements would be made:

1. **Streaming Data Ingestion (Apache Kafka):** 
   Currently, the graph engine executes over static snapshot variables. To scale, we would pipe live incoming transaction JSON payloads through an Apache Kafka messaging queue, allowing the graph to update heuristically in real-time.
2. **Graph Database Substrate (Neo4j):** 
   While Python `NetworkX` is excellent for in-memory graph clustering, it lacks persistence logic. We would migrate the underlying data-store natively to **Neo4j** (via Cypher queries), allowing the system to query relationships spanning billions of historical nodes instantly.
3. **Multi-Modal AI Explanations:**
   The Copilot narrative engine could be augmented using multimodal RAG (Retrieval-Augmented Generation) to cross-reference historical enterprise fraud playbooks, citing previous CVEs or known malicious IP registries in its generated risk reports.
4. **K8s Containerization:**
   Decoupling the analytical engine from the web server using Docker and deploying it on Kubernetes pods with auto-scaling capabilities to handle peak holiday transaction spikes without latency degradation.
