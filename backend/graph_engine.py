import networkx as nx
from faker import Faker
import random
import uuid

fake = Faker()

class FraudGraphEngine:
    def __init__(self):
        self.G = nx.Graph()
        self.transactions = []
        self.fraud_cluster_users = []

    def generate_synthetic_data(self, normal_count=50, fraud_ring_size=5):
        # Generate Normal Transactions (1 User -> 1 IP -> 1 Device)
        for _ in range(normal_count):
            user_id = f"U_{fake.unique.random_number(digits=5)}"
            ip_addr = fake.ipv4()
            device_id = f"DEV_{uuid.uuid4().hex[:8]}"
            merchant = f"M_{fake.company().replace(' ', '_').replace(',', '')}"
            amount = round(random.uniform(10.0, 500.0), 2)
            
            self.transactions.append({
                "user": user_id, "ip": ip_addr, "device": device_id, 
                "merchant": merchant, "amount": amount, "is_fraud": False
            })

        # Inject Fraud Ring: Many distinct users sharing the SAME Device and hitting the SAME Merchant
        fraud_ip = fake.ipv4()
        fraud_dev = f"DEV_{uuid.uuid4().hex[:8]}"
        fraud_merchant = f"M_Shady_Crypto_Exchange"
        
        for _ in range(fraud_ring_size):
            user_id = f"U_{fake.unique.random_number(digits=5)}"
            self.fraud_cluster_users.append(user_id)
            amount = round(random.uniform(900.0, 2000.0), 2)
            self.transactions.append({
                "user": user_id, "ip": fraud_ip, "device": fraud_dev, 
                "merchant": fraud_merchant, "amount": amount, "is_fraud": True
            })

    def build_graph(self):
        for tx in self.transactions:
            u = tx["user"]
            ip = tx["ip"]
            dev = tx["device"]
            m = tx["merchant"]
            
            # Nodes
            self.G.add_node(u, group=1, label="User")
            self.G.add_node(ip, group=2, label="IP")
            self.G.add_node(dev, group=3, label="Device")
            self.G.add_node(m, group=4, label="Merchant")
            
            # Edges
            self.G.add_edge(u, ip, relation="USED_IP")
            self.G.add_edge(u, dev, relation="USED_DEVICE")
            self.G.add_edge(u, m, relation="TRANSACTED", amount=tx["amount"])

    def detect_fraud_ring(self):
        """
        Uses Degree Centrality anomaly detection. In retail banking, 1 hardware device 
        should roughly equal 1 user. If degree centrality for a DEV node spikes to multiple 
        Users, flag it as a ring.
        """
        flagged_nodes = []
        
        for node in self.G.nodes():
            if "DEV_" in node or str(node).count('.') == 3: # It's a Device or IP
                # Check connected users
                user_neighbors = [n for n in self.G.neighbors(node) if "U_" in str(n)]
                if len(user_neighbors) >= 3:
                    # Anomaly found!
                    # What merchants did these users transact with?
                    merchants_involved = set()
                    total_stolen = 0
                    for u in user_neighbors:
                        for n in self.G.neighbors(u):
                            if "M_" in str(n):
                                merchants_involved.add(n)
                                amount = self.G.edges[u, n].get("amount", 0)
                                total_stolen += amount

                    flagged_nodes.append({
                        "central_anomaly_node": node,
                        "node_type": self.G.nodes[node].get("label"),
                        "compromised_users": user_neighbors,
                        "targeted_merchants": list(merchants_involved),
                        "total_fraud_value": round(total_stolen, 2)
                    })
                    
        return flagged_nodes
        
    def get_graph_data_for_ui(self):
        data = nx.node_link_data(self.G)
        return data
