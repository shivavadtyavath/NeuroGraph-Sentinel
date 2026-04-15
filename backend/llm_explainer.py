import os
from dotenv import load_dotenv
load_dotenv()
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
import json

class GraphFraudLLM:
    def __init__(self):
        # Uses Open-Source Llama API via Groq
        try:
            self.llm = ChatGroq(model_name="llama-3.3-70b-versatile")
        except Exception as e:
            self.llm = None
            self.error = str(e)
            
    def generate_fraud_report(self, anomaly_data: dict) -> str:
        if not self.llm:
            return f"**LLM Offline**. Please set your `GROQ_API_KEY` to enable the Agentic Explainer. Groq is free. Exception: {self.error}"
            
        template = """
        You are an expert Graph Intelligence Fraud Analyst at a major financial institution (Mastercard/Amex/Piramal).
        
        Our Graph Topography Engine has flagged an anomalous subgraph in the transactional network via high Degree Centrality.
        
        Raw Anomaly Subgraph Data:
        {data}
        
        Write a concise, highly professional Risk Assessment Report (in Markdown format) explaining to the Risk Operations team WHY this topological structure is indicative of a Fraud Ring. 
        
        Key points to address algebraically/structurally:
        1. Why multiple distinct users (U_xxx) sharing the exact same hardware device (DEV_xxx) and draining high amounts to the same merchant is a classic Account Takeover (ATO) or Money Laundering ring pattern.
        2. Give a formal recommendation on blocking the central Device/IP node, rather than just the users.
        
        Limit to 2-3 paragraphs. Be stern, analytical, and use Graph Data Science terminology.
        """
        
        prompt = PromptTemplate.from_template(template)
        chain = prompt | self.llm
        
        try:
            response = chain.invoke({"data": json.dumps(anomaly_data, indent=2)})
            return response.content
        except Exception as e:
            return f"Error connecting to Open Source API Models: {str(e)}"
