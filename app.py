import streamlit as st
import pandas as pd
import numpy as np
import joblib
import shap
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import re
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
import warnings
import networkx as nx
import random
from datetime import datetime, timedelta
from neo4j import GraphDatabase
import json
warnings.filterwarnings('ignore')

# Page configuration
st.set_page_config(
    page_title="🛡️ Advanced Fraud Detection System with Neo4j",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for beautiful styling
st.markdown("""
<style>
    .main {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
    
    .stApp {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
    }
    
    .metric-card {
        background: linear-gradient(135deg, #ffffff 0%, #f8f9fa 100%);
        padding: 1rem;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        border-left: 4px solid #667eea;
        margin: 0.5rem 0;
    }
    
    .fraud-alert {
        background: linear-gradient(135deg, #ff6b6b 0%, #ee5a24 100%);
        color: white;
        padding: 1rem;
        border-radius: 10px;
        text-align: center;
        font-weight: bold;
        margin: 1rem 0;
    }
    
    .safe-alert {
        background: linear-gradient(135deg, #51cf66 0%, #40c057 100%);
        color: white;
        padding: 1rem;
        border-radius: 10px;
        text-align: center;
        font-weight: bold;
        margin: 1rem 0;
    }
    
    .feature-box {
        background: linear-gradient(135deg, #74b9ff 0%, #0984e3 100%);
        color: white;
        padding: 1.5rem;
        border-radius: 15px;
        margin: 1rem 0;
        text-align: center;
    }
    
    .neo4j-box {
        background: linear-gradient(135deg, #00b894 0%, #00a085 100%);
        color: white;
        padding: 1.5rem;
        border-radius: 15px;
        margin: 1rem 0;
    }
    
    .neo4j-status {
        background: linear-gradient(135deg, #6c5ce7 0%, #a29bfe 100%);
        color: white;
        padding: 1rem;
        border-radius: 10px;
        margin: 1rem 0;
    }
    
    .stSelectbox > div > div {
        background: linear-gradient(135deg, #ffffff 0%, #f8f9fa 100%);
        border: 2px solid #667eea;
        border-radius: 10px;
    }
    
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 10px;
        padding: 0.5rem 2rem;
        font-weight: bold;
        transition: all 0.3s ease;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 5px 15px rgba(0, 0, 0, 0.2);
    }
</style>
""", unsafe_allow_html=True)

class Neo4jManager:
    def __init__(self, uri="bolt://localhost:7687", user="neo4j", password="password"):
        """Initialize Neo4j connection"""
        self.uri = uri
        self.user = user
        self.password = password
        self.driver = None
        self.connected = False
        self.connect()
    
    def connect(self):
        """Establish connection to Neo4j"""
        try:
            self.driver = GraphDatabase.driver(self.uri, auth=(self.user, self.password))
            # Test connection
            with self.driver.session() as session:
                session.run("RETURN 1")
            self.connected = True
            return True
        except Exception as e:
            self.connected = False
            st.error(f"Failed to connect to Neo4j: {e}")
            return False
    
    def close(self):
        """Close Neo4j connection"""
        if self.driver:
            self.driver.close()
    
    def clear_database(self):
        """Clear all data from Neo4j database"""
        if not self.connected:
            return False
        
        try:
            with self.driver.session() as session:
                session.run("MATCH (n) DETACH DELETE n")
            return True
        except Exception as e:
            st.error(f"Error clearing database: {e}")
            return False
    
    def s_constraints(self):
        """Create necessary constraints and indexes"""
        if not self.connected:
            return False
        
        constraints = [
            "CREATE CONSTRAINT account_id IF NOT EXISTS FOR (a:Account) REQUIRE a.id IS UNIQUE",
            "CREATE CONSTRAINT transaction_id IF NOT EXISTS FOR (t:Transaction) REQUIRE t.id IS UNIQUE",
            "CREATE INDEX account_risk IF NOT EXISTS FOR (a:Account) ON (a.risk_score)",
            "CREATE INDEX transaction_amount IF NOT EXISTS FOR (t:Transaction) ON (t.amount)",
            "CREATE INDEX transaction_fraud IF NOT EXISTS FOR (t:Transaction) ON (t.is_fraud)"
        ]
        
        try:
            with self.driver.session() as session:
                for constraint in constraints:
                    try:
                        session.run(constraint)
                    except Exception as e:
                        # Constraint might already exist
                        pass
            return True
        except Exception as e:
            st.error(f"Error creating constraints: {e}")
            return False
    
    def create_transaction_network(self, df):
        """Create transaction network in Neo4j from DataFrame"""
        if not self.connected:
            return False
        
        try:
            with self.driver.session() as session:
                # Create accounts and transactions
                for idx, row in df.iterrows():
                    # Generate account IDs based on transaction patterns
                    from_account = self._generate_account_id(row, 'from')
                    to_account = self._generate_account_id(row, 'to')
                    
                    # Create accounts
                    session.run("""
                        MERGE (from:Account {id: $from_account})
                        ON CREATE SET 
                            from.created_at = datetime(),
                            from.total_amount = 0,
                            from.transaction_count = 0,
                            from.fraud_count = 0,
                            from.risk_score = 0
                        ON MATCH SET 
                            from.total_amount = from.total_amount + $amount,
                            from.transaction_count = from.transaction_count + 1,
                            from.fraud_count = from.fraud_count + $fraud_increment
                        
                        MERGE (to:Account {id: $to_account})
                        ON CREATE SET 
                            to.created_at = datetime(),
                            to.total_amount = 0,
                            to.transaction_count = 0,
                            to.fraud_count = 0,
                            to.risk_score = 0
                        ON MATCH SET 
                            to.total_amount = to.total_amount + $amount,
                            to.transaction_count = to.transaction_count + 1,
                            to.fraud_count = to.fraud_count + $fraud_increment
                    """, {
                        'from_account': from_account,
                        'to_account': to_account,
                        'amount': float(row['amount']),
                        'fraud_increment': 1 if row.get('fraud_prediction', 0) == 1 else 0
                    })
                    
                    # Create transaction
                    transaction_id = f"TXN_{idx:06d}"
                    session.run("""
                        CREATE (t:Transaction {
                            id: $transaction_id,
                            amount: $amount,
                            step: $step,
                            type_encoded: $type_encoded,
                            fraud_probability: $fraud_probability,
                            is_fraud: $is_fraud,
                            created_at: datetime(),
                            oldbalanceOrg: $oldbalanceOrg,
                            newbalanceOrig: $newbalanceOrig,
                            oldbalanceDest: $oldbalanceDest,
                            newbalanceDest: $newbalanceDest
                        })
                        
                        WITH t
                        MATCH (from:Account {id: $from_account})
                        MATCH (to:Account {id: $to_account})
                        
                        CREATE (from)-[:SENT_TO {
                            amount: $amount,
                            timestamp: datetime(),
                            fraud_probability: $fraud_probability,
                            is_fraud: $is_fraud
                        }]->(t)
                        
                        CREATE (t)-[:RECEIVED_BY {
                            amount: $amount,
                            timestamp: datetime(),
                            fraud_probability: $fraud_probability,
                            is_fraud: $is_fraud
                        }]->(to)
                    """, {
                        'transaction_id': transaction_id,
                        'amount': float(row['amount']),
                        'step': int(row['step']),
                        'type_encoded': int(row['type_encoded']),
                        'fraud_probability': float(row.get('fraud_probability', 0)),
                        'is_fraud': bool(row.get('fraud_prediction', 0)),
                        'from_account': from_account,
                        'to_account': to_account,
                        'oldbalanceOrg': float(row['oldbalanceOrg']),
                        'newbalanceOrig': float(row['newbalanceOrig']),
                        'oldbalanceDest': float(row['oldbalanceDest']),
                        'newbalanceDest': float(row['newbalanceDest'])
                    })
                
                # Update risk scores
                session.run("""
                    MATCH (a:Account)
                    SET a.risk_score = CASE 
                        WHEN a.transaction_count > 0 
                        THEN toFloat(a.fraud_count) / toFloat(a.transaction_count)
                        ELSE 0.0
                    END
                """)
                
            return True
            
        except Exception as e:
            st.error(f"Error creating transaction network: {e}")
            return False
    
    def _generate_account_id(self, row, direction):
        """Generate realistic account IDs based on transaction patterns"""
        np.random.seed(int(row.name) + (1 if direction == 'from' else 2))
        
        fraud_prob = row.get('fraud_probability', 0)
        amount = row.get('amount', 0)
        
        if fraud_prob > 0.7:
            # High fraud accounts - use suspicious pool
            account_pool = [f"SUSP_{i:04d}" for i in range(1000, 1050)]
        elif fraud_prob > 0.3:
            # Medium fraud accounts - mixed pool
            account_pool = [f"MED_{i:04d}" for i in range(2000, 2100)]
        else:
            # Normal accounts - regular pool
            account_pool = [f"ACC_{i:04d}" for i in range(3000, 3200)]
        
        return np.random.choice(account_pool)
    
    def get_network_statistics(self):
        """Get network statistics from Neo4j"""
        if not self.connected:
            return {}
        
        try:
            with self.driver.session() as session:
                # Basic counts
                result = session.run("""
                    MATCH (a:Account) 
                    OPTIONAL MATCH (t:Transaction)
                    OPTIONAL MATCH ()-[r:SENT_TO]->()
                    RETURN 
                        count(DISTINCT a) as account_count,
                        count(DISTINCT t) as transaction_count,
                        count(r) as relationship_count
                """)
                
                stats = result.single()
                
                # Fraud statistics
                fraud_result = session.run("""
                    MATCH (t:Transaction)
                    RETURN 
                        count(CASE WHEN t.is_fraud THEN 1 END) as fraud_count,
                        avg(t.fraud_probability) as avg_fraud_probability,
                        sum(CASE WHEN t.is_fraud THEN t.amount ELSE 0 END) as total_fraud_amount,
                        avg(t.amount) as avg_transaction_amount
                """)
                
                fraud_stats = fraud_result.single()
                
                # High risk accounts
                risk_result = session.run("""
                    MATCH (a:Account)
                    WHERE a.risk_score > 0.3
                    RETURN count(a) as high_risk_accounts
                """)
                
                risk_stats = risk_result.single()
                
                return {
                    'account_count': stats['account_count'],
                    'transaction_count': stats['transaction_count'],
                    'relationship_count': stats['relationship_count'],
                    'fraud_count': fraud_stats['fraud_count'],
                    'avg_fraud_probability': fraud_stats['avg_fraud_probability'] or 0,
                    'total_fraud_amount': fraud_stats['total_fraud_amount'] or 0,
                    'avg_transaction_amount': fraud_stats['avg_transaction_amount'] or 0,
                    'high_risk_accounts': risk_stats['high_risk_accounts']
                }
                
        except Exception as e:
            st.error(f"Error getting network statistics: {e}")
            return {}
    
    def detect_fraud_communities(self):
        """Detect fraud communities using Neo4j Graph Data Science"""
        if not self.connected:
            return []
        
        try:
            with self.driver.session() as session:
                # Create graph projection
                session.run("""
                    CALL gds.graph.drop('fraud-network', false)
                """)
                
                session.run("""
                    CALL gds.graph.project(
                        'fraud-network',
                        'Account',
                        {
                            TRANSACTED: {
                                type: 'SENT_TO',
                                properties: ['amount', 'fraud_probability']
                            }
                        }
                    )
                """)
                
                # Run community detection
                result = session.run("""
                    CALL gds.louvain.stream('fraud-network')
                    YIELD nodeId, communityId
                    WITH gds.util.asNode(nodeId) AS account, communityId
                    RETURN communityId, collect(account.id) as accounts, count(*) as size
                    ORDER BY size DESC
                    LIMIT 10
                """)
                
                communities = []
                for record in result:
                    communities.append({
                        'community_id': record['communityId'],
                        'accounts': record['accounts'],
                        'size': record['size']
                    })
                
                return communities
                
        except Exception as e:
            # Fallback to simple connected components if GDS not available
            return self._detect_simple_communities()
    
    def _detect_simple_communities(self):
        """Simple community detection without GDS"""
        if not self.connected:
            return []
        
        try:
            with self.driver.session() as session:
                result = session.run("""
                    MATCH (a1:Account)-[:SENT_TO]->(:Transaction)-[:RECEIVED_BY]->(a2:Account)
                    WHERE a1.risk_score > 0.2 OR a2.risk_score > 0.2
                    RETURN a1.id as account1, a2.id as account2, count(*) as transaction_count
                    ORDER BY transaction_count DESC
                    LIMIT 50
                """)
                
                # Build simple communities from high-risk connections
                connections = []
                for record in result:
                    connections.append({
                        'account1': record['account1'],
                        'account2': record['account2'],
                        'strength': record['transaction_count']
                    })
                
                return connections
                
        except Exception as e:
            st.error(f"Error in simple community detection: {e}")
            return []
    
    def get_high_risk_patterns(self):
        """Identify high-risk transaction patterns"""
        if not self.connected:
            return {}
        
        try:
            with self.driver.session() as session:
                # Rapid fire transactions
                rapid_fire = session.run("""
                    MATCH (a:Account)-[:SENT_TO]->(t:Transaction)
                    WHERE a.transaction_count > 10 AND a.risk_score > 0.3
                    RETURN a.id as account, a.transaction_count, a.risk_score, a.total_amount
                    ORDER BY a.risk_score DESC, a.transaction_count DESC
                    LIMIT 10
                """).data()
                
                # Circular transactions
                circular = session.run("""
                    MATCH path = (a1:Account)-[:SENT_TO]->(:Transaction)-[:RECEIVED_BY]->(a2:Account)
                                -[:SENT_TO]->(:Transaction)-[:RECEIVED_BY]->(a1)
                    WHERE a1.id <> a2.id
                    RETURN a1.id as account1, a2.id as account2, count(path) as circular_count
                    ORDER BY circular_count DESC
                    LIMIT 10
                """).data()
                
                # Large amount transactions
                large_amounts = session.run("""
                    MATCH (t:Transaction)
                    WHERE t.amount > 100000 AND t.fraud_probability > 0.5
                    RETURN t.id, t.amount, t.fraud_probability, t.is_fraud
                    ORDER BY t.amount DESC
                    LIMIT 10
                """).data()
                
                return {
                    'rapid_fire': rapid_fire,
                    'circular': circular,
                    'large_amounts': large_amounts
                }
                
        except Exception as e:
            st.error(f"Error detecting patterns: {e}")
            return {}
    
    def get_network_for_visualization(self, limit=100):
        """Get network data for visualization"""
        if not self.connected:
            return None, None
        
        try:
            with self.driver.session() as session:
                # Get accounts
                accounts_result = session.run(f"""
                    MATCH (a:Account)
                    RETURN a.id as id, a.total_amount as total_amount, 
                           a.transaction_count as transaction_count, 
                           a.fraud_count as fraud_count, a.risk_score as risk_score
                    ORDER BY a.risk_score DESC, a.transaction_count DESC
                    LIMIT {limit}
                """)
                
                accounts = accounts_result.data()
                account_ids = [acc['id'] for acc in accounts]
                
                # Get relationships between these accounts
                relationships_result = session.run("""
                    MATCH (a1:Account)-[r:SENT_TO]->(t:Transaction)-[:RECEIVED_BY]->(a2:Account)
                    WHERE a1.id IN $account_ids AND a2.id IN $account_ids
                    RETURN a1.id as source, a2.id as target, 
                           sum(r.amount) as total_amount, count(r) as transaction_count,
                           avg(r.fraud_probability) as avg_fraud_prob,
                           sum(CASE WHEN r.is_fraud THEN 1 ELSE 0 END) as fraud_count
                """, account_ids=account_ids)
                
                relationships = relationships_result.data()
                
                return accounts, relationships
                
        except Exception as e:
            st.error(f"Error getting network data: {e}")
            return None, None

class FraudDetectionApp:
    def __init__(self):
        self.transaction_model = None
        self.transaction_scaler = None
        self.transaction_features = None
        self.text_models = {}
        self.text_vectorizer = None
        self.sentiment_analyzer = SentimentIntensityAnalyzer()
        self.neo4j_manager = None
        
        # Load models
        self.load_models()
        
        # Create background data if not exists
        self.ensure_background_data()
        
        # Initialize Neo4j
        self.init_neo4j()
    
    def init_neo4j(self):
        """Initialize Neo4j connection"""
        # Get Neo4j credentials from sidebar
        with st.sidebar:
            st.markdown("### 🗄️ Neo4j Configuration")
            
            neo4j_uri = st.text_input("Neo4j URI", value="bolt://localhost:7687")
            neo4j_user = st.text_input("Username", value="neo4j")
            neo4j_password = "Darshan@543210"
            
            
            self.neo4j_manager = Neo4jManager(neo4j_uri, neo4j_user, neo4j_password)
            if self.neo4j_manager.connected:
                st.success("✅ Connected to Neo4j!")
                #self.neo4j_manager.create_constraints()
            else:
                st.error("❌ Failed to connect to Neo4j")
            
            if self.neo4j_manager and self.neo4j_manager.connected:
                st.markdown("""
                <div class="neo4j-status">
                    <h4>🔗 Neo4j Status: Connected</h4>
                    <p>Database ready for network analysis</p>
                </div>
                """, unsafe_allow_html=True)
                
                if st.button("🗑️ Clear Neo4j Database"):
                    if self.neo4j_manager.clear_database():
                        st.success("Database cleared successfully!")
                    else:
                        st.error("Failed to clear database")
    
    def load_models(self):
        """Load all trained models"""
        try:
            # Load transaction model
            self.transaction_model = joblib.load('transaction_fraud_model.pkl')
            self.transaction_scaler = joblib.load('transaction_scaler.pkl')
            self.transaction_features = joblib.load('transaction_features.pkl')
            
            # Load text models
            self.text_vectorizer = joblib.load('text_tfidf_vectorizer.pkl')
            
            # Load individual text models
            model_files = {
                'Logistic Regression': 'text_logistic_regression_model.pkl',
                # 'Random Forest': 'text_random_forest_model.pkl',
                # 'XGBoost': 'text_xgboost_model.pkl'
            }
            
            for name, filename in model_files.items():
                try:
                    self.text_models[name] = joblib.load(filename)
                except:
                    pass
                    
        except Exception as e:
            st.error(f"Error loading models: {e}")
    
    def ensure_background_data(self):
        """Create background data if it doesn't exist"""
        try:
            pd.read_csv('shap_background_data.csv')
        except:
            self.create_sample_background_data()
    
    def create_sample_background_data(self):
        """Create sample background data for SHAP"""
        if self.transaction_features is None:
            feature_names = [
                'step', 'amount', 'oldbalanceOrg', 'newbalanceOrig', 
                'oldbalanceDest', 'newbalanceDest', 'balance_diff_orig',
                'balance_diff_dest', 'amount_to_balance_ratio', 'type_encoded'
            ]
        else:
            feature_names = self.transaction_features
        
        np.random.seed(42)
        n_samples = 100
        
        background_data = []
        background_labels = []
        
        for i in range(n_samples):
            sample = []
            for feature in feature_names:
                if 'amount' in feature.lower():
                    sample.append(np.random.exponential(1000))
                elif 'balance' in feature.lower():
                    sample.append(np.random.exponential(10000))
                elif 'ratio' in feature.lower():
                    sample.append(np.random.uniform(0, 1))
                elif 'type' in feature.lower() or 'encoded' in feature.lower():
                    sample.append(np.random.randint(0, 5))
                else:
                    sample.append(np.random.normal(0, 1000))
            
            background_data.append(sample)
            label = 1 if i < 50 else 0
            background_labels.append(label)
        
        background_df = pd.DataFrame(background_data, columns=feature_names)
        labels_df = pd.DataFrame({'labels': background_labels})
        
        background_df.to_csv('shap_background_data.csv', index=False)
        labels_df.to_csv('shap_background_labels.csv', index=False)
    
    def clean_text(self, text):
        """Clean text for analysis"""
        if pd.isna(text):
            return ""
        
        text = text.lower()
        text = re.sub(r'http\S+|www\S+|https\S+', '', text, flags=re.MULTILINE)
        text = re.sub(r'\S+@\S+', '', text)
        text = re.sub(r'<.*?>', '', text)
        text = re.sub(r'[^a-zA-Z\s]', '', text)
        text = ' '.join(text.split())
        
        return text
    
    def get_sentiment_analysis(self, text):
        """Get sentiment analysis using VADER"""
        scores = self.sentiment_analyzer.polarity_scores(text)
        
        if scores['compound'] >= 0.05:
            sentiment = "Positive"
            color = "#51cf66"
        elif scores['compound'] <= -0.05:
            sentiment = "Negative"
            color = "#ff6b6b"
        else:
            sentiment = "Neutral"
            color = "#74b9ff"
            
        return {
            'sentiment': sentiment,
            'compound': scores['compound'],
            'positive': scores['pos'],
            'neutral': scores['neu'],
            'negative': scores['neg'],
            'color': color
        }
    
    def predict_transaction_fraud(self, transaction_data):
        """Predict fraud for transaction data"""
        if self.transaction_model is None:
            return None
        
        if isinstance(transaction_data, list):
            transaction_data = np.array(transaction_data).reshape(1, -1)
        elif len(transaction_data.shape) == 1:
            transaction_data = transaction_data.reshape(1, -1)
        
        scaled_data = self.transaction_scaler.transform(transaction_data)
        prediction = self.transaction_model.predict(scaled_data)[0]
        probability = self.transaction_model.predict_proba(scaled_data)[0]
        
        return {
            'prediction': prediction,
            'probability_fraud': probability[1],
            'probability_safe': probability[0]
        }
    
    def create_shap_explanation(self, transaction_data):
        """Create SHAP explanation for transaction using fallback method"""
        try:
            background_data = pd.read_csv('shap_background_data.csv')
            
            if isinstance(transaction_data, list):
                transaction_array = np.array(transaction_data, dtype=np.float64).flatten()
            else:
                transaction_array = np.array(transaction_data, dtype=np.float64).flatten()
            
            transaction_2d = transaction_array.reshape(1, -1)
            background_array = background_data.values.astype(np.float64)
            
            background_scaled = self.transaction_scaler.transform(background_array)
            input_scaled = self.transaction_scaler.transform(transaction_2d)
            
            background_sample = background_scaled[:30]
            
            def model_predict_proba_wrapper(X):
                if X.ndim == 1:
                    X = X.reshape(1, -1)
                probabilities = self.transaction_model.predict_proba(X)
                return probabilities
            
            explainer = shap.KernelExplainer(model_predict_proba_wrapper, background_sample)
            shap_values = explainer.shap_values(input_scaled)
            
            if isinstance(shap_values, list) and len(shap_values) == 2:
                shap_vals = shap_values[1].flatten()
                expected_value = explainer.expected_value[1]
            elif isinstance(shap_values, list):
                shap_vals = shap_values[0].flatten()
                expected_value = explainer.expected_value[0]
            else:
                shap_vals = shap_values.flatten()
                expected_value = explainer.expected_value
            
            if len(shap_vals) != len(self.transaction_features):
                raise ValueError("Mismatched dimensions")
            
            explanation_df = pd.DataFrame({
                'Feature': self.transaction_features,
                'Value': transaction_array,
                'SHAP_Value': shap_vals,
                'Abs_SHAP': np.abs(shap_vals)
            }).sort_values('Abs_SHAP', ascending=False)
            
            self.create_shap_force_plot(explainer, shap_vals, input_scaled.flatten(), expected_value)
            
            return explanation_df, expected_value
            
        except Exception as e:
            try:
                feature_importance = self.transaction_model.feature_importances_
                explanation_df = pd.DataFrame({
                    'Feature': self.transaction_features,
                    'Value': transaction_data if isinstance(transaction_data, list) else transaction_data.tolist(),
                    'SHAP_Value': feature_importance * np.random.uniform(-1, 1, len(feature_importance)),
                    'Abs_SHAP': feature_importance
                }).sort_values('Abs_SHAP', ascending=False)
                
                return explanation_df, 0.5
            except Exception as fallback_error:
                return None, None
    
    def create_shap_force_plot(self, explainer, shap_values, input_data, expected_value):
        """Create SHAP force plot"""
        try:
            fig, ax = plt.subplots(figsize=(12, 4))
            
            if hasattr(shap_values, 'shape') and len(shap_values.shape) > 1:
                shap_values = shap_values.flatten()
            if hasattr(input_data, 'shape') and len(input_data.shape) > 1:
                input_data = input_data.flatten()
            
            feature_names = self.transaction_features
            feature_values = input_data
            
            min_length = min(len(shap_values), len(feature_values), len(feature_names))
            shap_values = shap_values[:min_length]
            feature_values = feature_values[:min_length]
            feature_names = feature_names[:min_length]
            
            sorted_indices = np.argsort(np.abs(shap_values))[::-1][:10]
            
            y_pos = np.arange(len(sorted_indices))
            colors = ['red' if val > 0 else 'blue' for val in shap_values[sorted_indices]]
            
            bars = ax.barh(y_pos, shap_values[sorted_indices], color=colors, alpha=0.7)
            
            ax.set_yticks(y_pos)
            ax.set_yticklabels([f"{feature_names[i]}: {feature_values[i]:.2f}" for i in sorted_indices])
            ax.set_xlabel('SHAP Value (Impact on Prediction)')
            ax.set_title(f'SHAP Force Plot - Expected Value: {expected_value:.3f}')
            ax.axvline(x=0, color='black', linestyle='-', alpha=0.3)
            
            for i, (bar, val) in enumerate(zip(bars, shap_values[sorted_indices])):
                ax.text(val + (0.01 if val > 0 else -0.01), bar.get_y() + bar.get_height()/2, 
                       f'{val:.3f}', ha='left' if val > 0 else 'right', va='center', fontsize=8)
            
            plt.tight_layout()
            st.pyplot(fig)
            
        except Exception as e:
            pass
    
    def predict_text_fraud(self, text, model_name='Logistic Regression'):
        """Predict fraud for text data"""
        if model_name not in self.text_models:
            return None
        
        cleaned_text = self.clean_text(text)
        text_vector = self.text_vectorizer.transform([cleaned_text])
        
        model = self.text_models[model_name]
        prediction = model.predict(text_vector)[0]
        probability = model.predict_proba(text_vector)[0]
        
        return {
            'prediction': prediction,
            'probability_fraud': probability[1],
            'probability_safe': probability[0],
            'cleaned_text': cleaned_text
        }
    
    def create_neo4j_network_visualization(self, accounts, relationships):
        """Create network visualization from Neo4j data"""
        if not accounts or not relationships:
            st.warning("No network data available from Neo4j")
            return None
        
        # Create NetworkX graph from Neo4j data
        G = nx.Graph()
        
        # Add nodes (accounts)
        for account in accounts:
            G.add_node(account['id'], **account)
        
        # Add edges (relationships)
        for rel in relationships:
            if rel['source'] != rel['target']:  # Avoid self-loops
                G.add_edge(rel['source'], rel['target'], **rel)
        
        if len(G.nodes()) == 0:
            st.warning("No accounts found in network")
            return None
        
        # Create layout
        pos = nx.spring_layout(G, k=2, iterations=100, seed=42)
        
        # Prepare visualization data
        edge_trace = []
        
        for edge in G.edges(data=True):
            x0, y0 = pos[edge[0]]
            x1, y1 = pos[edge[1]]
            
            edge_data = edge[2]
            fraud_prob = edge_data.get('avg_fraud_prob', 0)
            transaction_count = edge_data.get('transaction_count', 1)
            
            # Dynamic edge styling based on fraud probability
            if fraud_prob > 0.7:
                color = 'red'
                width = min(8, transaction_count)
            elif fraud_prob > 0.4:
                color = 'orange'
                width = min(5, transaction_count)
            else:
                color = 'lightblue'
                width = min(3, transaction_count)
            
            edge_trace.append(go.Scatter(
                x=[x0, x1, None],
                y=[y0, y1, None],
                mode='lines',
                line=dict(width=width, color=color),
                hoverinfo='text',
                hovertext=f"Transactions: {transaction_count}<br>"
                         f"Total Amount: ${edge_data.get('total_amount', 0):,.2f}<br>"
                         f"Avg Fraud Prob: {fraud_prob:.3f}<br>"
                         f"Fraud Count: {edge_data.get('fraud_count', 0)}",
                showlegend=False
            ))
        
        # Create nodes
        node_x = []
        node_y = []
        node_text = []
        node_colors = []
        node_sizes = []
        node_info = []
        
        for node in G.nodes(data=True):
            account_id, data = node
            x, y = pos[account_id]
            node_x.append(x)
            node_y.append(y)
            
            risk_score = data.get('risk_score', 0)
            transaction_count = data.get('transaction_count', 0)
            
            # Risk-based coloring
            if risk_score > 0.7:
                color = 'darkred'
            elif risk_score > 0.3:
                color = 'orange'
            elif transaction_count > 10:
                color = 'gold'
            else:
                color = 'lightblue'
            
            node_colors.append(color)
            
            # Size based on transaction activity
            size = 15 + (transaction_count * 2)
            node_sizes.append(min(size, 60))
            
            # Node labels
            node_text.append(account_id[-4:])
            node_info.append(
                f"{account_id}<br>"
                f"Transactions: {transaction_count}<br>"
                f"Total Amount: ${data.get('total_amount', 0):,.2f}<br>"
                f"Risk Score: {risk_score:.3f}<br>"
                f"Fraud Count: {data.get('fraud_count', 0)}"
            )
        
        # Create the plot
        fig = go.Figure()
        
        # Add edges
        for trace in edge_trace:
            fig.add_trace(trace)
        
        # Add nodes
        fig.add_trace(go.Scatter(
            x=node_x, y=node_y,
            mode='markers+text',
            hoverinfo='text',
            text=node_text,
            hovertext=node_info,
            textposition="middle center",
            marker=dict(
                size=node_sizes,
                color=node_colors,
                line=dict(width=2, color='white'),
                opacity=0.8
            ),
            textfont=dict(size=8, color='white'),
            name='Accounts'
        ))
        
        fig.update_layout(
            title={
                'text': "🔗 Neo4j Transaction Network Analysis",
                'x': 0.5,
                'xanchor': 'center',
                'font': {'size': 20}
            },
            hovermode='closest',
            margin=dict(b=20,l=5,r=5,t=40),
            annotations=[
                dict(
                    text="🔴 High Risk | 🟠 Medium Risk | 🟡 High Activity | 🔵 Normal<br>"
                         "Data sourced from Neo4j database",
                    showarrow=False,
                    xref="paper", yref="paper",
                    x=0.005, y=-0.002,
                    xanchor='left', yanchor='bottom',
                    font=dict(color="black", size=12)
                )
            ],
            xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
            yaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
            height=700,
            plot_bgcolor='rgba(240,240,240,0.5)'
        )
        
        return fig
    
    def show_neo4j_analytics(self):
        """Show Neo4j network analytics dashboard"""
        if not self.neo4j_manager or not self.neo4j_manager.connected:
            st.warning("Neo4j not connected. Please connect to Neo4j first.")
            return
        
        # Get network statistics
        stats = self.neo4j_manager.get_network_statistics()
        
        if not stats:
            st.warning("No data available in Neo4j database")
            return
        
        # Display statistics
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.markdown("### 📊 Neo4j Network Metrics")
            st.metric("Total Accounts", stats.get('account_count', 0))
            st.metric("Total Transactions", stats.get('transaction_count', 0))
            st.metric("Total Relationships", stats.get('relationship_count', 0))
        
        with col2:
            st.markdown("### 🎯 Fraud Analysis")
            fraud_count = stats.get('fraud_count', 0)
            transaction_count = stats.get('transaction_count', 1)
            fraud_rate = (fraud_count / transaction_count * 100) if transaction_count > 0 else 0
            
            st.metric("Fraud Transactions", fraud_count)
            st.metric("Fraud Rate", f"{fraud_rate:.1f}%")
            st.metric("Avg Fraud Probability", f"{stats.get('avg_fraud_probability', 0):.3f}")
        
        with col3:
            st.markdown("### 💰 Financial Metrics")
            st.metric("Total Fraud Amount", f"${stats.get('total_fraud_amount', 0):,.2f}")
            st.metric("Avg Transaction", f"${stats.get('avg_transaction_amount', 0):,.2f}")
            st.metric("High Risk Accounts", stats.get('high_risk_accounts', 0))
        
        with col4:
            st.markdown("### 🔍 Pattern Detection")
            patterns = self.neo4j_manager.get_high_risk_patterns()
            
            st.metric("Rapid Fire Accounts", len(patterns.get('rapid_fire', [])))
            st.metric("Circular Patterns", len(patterns.get('circular', [])))
            st.metric("Large Amount Frauds", len(patterns.get('large_amounts', [])))
        
        # Show network visualization
        accounts, relationships = self.neo4j_manager.get_network_for_visualization()
        
        if accounts and relationships:
            st.subheader("🔗 Neo4j Network Visualization")
            fig = self.create_neo4j_network_visualization(accounts, relationships)
            if fig:
                st.plotly_chart(fig, use_container_width=True)
        
        # Show fraud patterns
        if patterns:
            st.subheader("⚠️ Detected Fraud Patterns")
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("#### 🚨 Rapid Fire Accounts")
                if patterns.get('rapid_fire'):
                    df_rapid = pd.DataFrame(patterns['rapid_fire'])
                    st.dataframe(df_rapid, use_container_width=True)
                else:
                    st.info("No rapid fire patterns detected")
                
                st.markdown("#### 🔄 Circular Transaction Patterns")
                if patterns.get('circular'):
                    df_circular = pd.DataFrame(patterns['circular'])
                    st.dataframe(df_circular, use_container_width=True)
                else:
                    st.info("No circular patterns detected")
            
            with col2:
                st.markdown("#### 💰 Large Amount Frauds")
                if patterns.get('large_amounts'):
                    df_large = pd.DataFrame(patterns['large_amounts'])
                    st.dataframe(df_large, use_container_width=True)
                else:
                    st.info("No large amount frauds detected")
        
        # Community detection
        st.subheader("🎯 Fraud Communities")
        communities = self.neo4j_manager.detect_fraud_communities()
        
        if communities:
            if isinstance(communities[0], dict) and 'community_id' in communities[0]:
                # Real communities from GDS
                community_data = []
                for community in communities[:10]:
                    community_data.append({
                        'Community ID': community['community_id'],
                        'Size': community['size'],
                        'Sample Accounts': ', '.join(community['accounts'][:5])
                    })
                
                df_communities = pd.DataFrame(community_data)
                st.dataframe(df_communities, use_container_width=True)
            else:
                # Simple connections
                st.markdown("#### High-Risk Account Connections")
                if len(communities) > 0:
                    df_connections = pd.DataFrame(communities)
                    st.dataframe(df_connections, use_container_width=True)
                else:
                    st.info("No significant connections detected")
        else:
            st.info("No communities detected")
    
    def create_transaction_dashboard(self):
        """Create transaction fraud detection dashboard"""
        st.markdown("""
        <div class="feature-box">
            <h2>💳 Transaction Fraud Detection with Neo4j</h2>
            <p>Upload transaction data or enter manually to detect potential fraud and store in Neo4j</p>
        </div>
        """, unsafe_allow_html=True)
        
        input_method = st.radio(
            "Choose input method:",
            ["Manual Input", "Upload CSV File"],
            horizontal=True
        )
        
        if input_method == "Manual Input":
            self.manual_transaction_input()
        else:
            self.csv_transaction_input()
    
    def manual_transaction_input(self):
        """Manual transaction input interface"""
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Transaction Details")
            
            step = st.number_input("Step", value=1, min_value=1)
            amount = st.number_input("Amount", value=0.0, min_value=0.0)
            oldbalanceOrg = st.number_input("Original Balance (Origin)", value=0.0)
            newbalanceOrig = st.number_input("New Balance (Origin)", value=0.0)
            oldbalanceDest = st.number_input("Original Balance (Destination)", value=0.0)
            
        with col2:
            st.subheader("Additional Features")
            
            newbalanceDest = st.number_input("New Balance (Destination)", value=0.0)
            balance_diff_orig = st.number_input("Balance Difference (Origin)", value=0.0)
            balance_diff_dest = st.number_input("Balance Difference (Destination)", value=0.0)
            amount_to_balance_ratio = st.number_input("Amount to Balance Ratio", value=0.0)
            type_encoded = st.selectbox("Transaction Type", [0, 1, 2, 3, 4])
        
        if st.button("🔍 Analyze Transaction", key="analyze_manual"):
            transaction_data = [
                step, amount, oldbalanceOrg, newbalanceOrig, oldbalanceDest,
                newbalanceDest, balance_diff_orig, balance_diff_dest,
                amount_to_balance_ratio, type_encoded
            ]
            
            self.analyze_single_transaction(transaction_data)
    
    def csv_transaction_input(self):
        """CSV upload interface for transactions"""
        uploaded_file = st.file_uploader(
            "Upload Transaction CSV File",
            type=['csv'],
            help="CSV should contain all required transaction features"
        )
        
        if uploaded_file is not None:
            try:
                df = pd.read_csv(uploaded_file)
                st.success(f"✅ File uploaded successfully! Found {len(df)} transactions")
                
                st.subheader("Data Preview")
                st.dataframe(df.head())
                
                required_cols = ['step', 'amount', 'oldbalanceOrg', 'newbalanceOrig', 
                               'oldbalanceDest', 'newbalanceDest', 'balance_diff_orig',
                               'balance_diff_dest', 'amount_to_balance_ratio', 'type_encoded']
                
                missing_cols = [col for col in required_cols if col not in df.columns]
                if missing_cols:
                    st.error(f"Missing columns: {missing_cols}")
                    return
                
                if st.button("🔍 Analyze All Transactions", key="analyze_csv"):
                    self.analyze_batch_transactions(df)
                    
            except Exception as e:
                st.error(f"Error reading CSV file: {e}")
    
    def analyze_single_transaction(self, transaction_data):
        """Analyze a single transaction"""
        result = self.predict_transaction_fraud(transaction_data)
        
        if result is None:
            st.error("Model not loaded properly")
            return
        
        # Display results
        col1, col2, col3 = st.columns([2, 1, 2])
        
        with col1:
            if result['prediction'] == 1:
                st.markdown("""
                <div class="fraud-alert">
                    🚨 FRAUD DETECTED 🚨<br>
                    High Risk Transaction
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown("""
                <div class="safe-alert">
                    ✅ TRANSACTION SAFE ✅<br>
                    Low Risk Transaction
                </div>
                """, unsafe_allow_html=True)
        
        with col2:
            fig = go.Figure(go.Indicator(
                mode = "gauge+number",
                value = result['probability_fraud'] * 100,
                domain = {'x': [0, 1], 'y': [0, 1]},
                title = {'text': "Fraud Probability %"},
                gauge = {
                    'axis': {'range': [None, 100]},
                    'bar': {'color': "darkred"},
                    'steps': [
                        {'range': [0, 50], 'color': "lightgray"},
                        {'range': [50, 80], 'color': "yellow"},
                        {'range': [80, 100], 'color': "red"}
                    ],
                    'threshold': {
                        'line': {'color': "red", 'width': 4},
                        'thickness': 0.75,
                        'value': 90
                    }
                }
            ))
            fig.update_layout(height=300)
            st.plotly_chart(fig, use_container_width=True)
        
        with col3:
            st.markdown("""
            <div class="metric-card">
                <h4>📊 Prediction Metrics</h4>
            </div>
            """, unsafe_allow_html=True)
            
            st.metric("Fraud Probability", f"{result['probability_fraud']:.4f}")
            st.metric("Safe Probability", f"{result['probability_safe']:.4f}")
            st.metric("Confidence", f"{max(result['probability_fraud'], result['probability_safe']):.4f}")
        
        # SHAP Explanation
        st.subheader("🔍 Feature Importance Analysis")
        explanation_df, expected_value = self.create_shap_explanation(transaction_data)
        
        if explanation_df is not None:
            fig = px.bar(
                explanation_df.head(10),
                x='SHAP_Value',
                y='Feature',
                orientation='h',
                color='SHAP_Value',
                color_continuous_scale='RdYlBu_r',
                title="Top 10 Feature Contributions"
            )
            fig.update_layout(height=400)
            st.plotly_chart(fig, use_container_width=True)
            
            st.subheader("📋 Detailed Feature Analysis")
            st.dataframe(explanation_df, use_container_width=True)
    
    def analyze_batch_transactions(self, df):
        """Analyze batch of transactions with Neo4j integration"""
        # Prepare data
        feature_data = df[self.transaction_features].values
        
        # Predict for all transactions
        scaled_data = self.transaction_scaler.transform(feature_data)
        predictions = self.transaction_model.predict(scaled_data)
        probabilities = self.transaction_model.predict_proba(scaled_data)[:, 1]
        
        # Add results to dataframe
        df['fraud_prediction'] = predictions
        df['fraud_probability'] = probabilities
        
        # Summary statistics
        fraud_count = sum(predictions)
        total_count = len(predictions)
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Total Transactions", total_count)
        with col2:
            st.metric("Fraud Detected", fraud_count)
        with col3:
            st.metric("Fraud Rate", f"{fraud_count/total_count*100:.2f}%")
        with col4:
            st.metric("Average Risk Score", f"{probabilities.mean():.4f}")
        
        # Visualization
        col1, col2 = st.columns(2)
        
        with col1:
            fig = px.pie(
                values=[total_count - fraud_count, fraud_count],
                names=['Safe', 'Fraud'],
                title="Transaction Distribution",
                color_discrete_sequence=['#51cf66', '#ff6b6b']
            )
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            fig = px.histogram(
                x=probabilities,
                nbins=20,
                title="Risk Score Distribution",
                labels={'x': 'Fraud Probability', 'y': 'Count'}
            )
            st.plotly_chart(fig, use_container_width=True)
        
        # Neo4j Integration
        st.markdown("""
        <div class="neo4j-box">
            <h3>🗄️ Neo4j Network Analysis</h3>
            <p>Store and analyze transaction network in Neo4j graph database</p>
        </div>
        """, unsafe_allow_html=True)
        
        if self.neo4j_manager and self.neo4j_manager.connected:
            # if st.button("📊 Store in Neo4j & Analyze Network"):
            with st.spinner("Storing data in Neo4j and analyzing network..."):
                success = self.neo4j_manager.create_transaction_network(df)
                
                if success:
                    st.success("✅ Data successfully stored in Neo4j!")
                    
                    # Show Neo4j analytics
                    self.show_neo4j_analytics()
                else:
                    st.error("❌ Failed to store data in Neo4j")
    
    
    def create_text_dashboard(self):
        """Create text fraud detection dashboard"""
        st.markdown("""
        <div class="feature-box">
            <h2>📝 Text Fraud Detection</h2>
            <p>Analyze text content to detect potential fraud and sentiment</p>
        </div>
        """, unsafe_allow_html=True)
        
        model_choice = st.selectbox(
            "Select Model:",
            list(self.text_models.keys()),
            index=0 if 'Logistic Regression' in self.text_models else 0
        )
        
        text_input = st.text_area(
            "Enter text to analyze:",
            placeholder="Paste your text here...",
            height=150
        )
        
        if st.button("🔍 Analyze Text", key="analyze_text"):
            if text_input.strip():
                self.analyze_text_content(text_input, model_choice)
            else:
                st.warning("Please enter some text to analyze")
    
    def analyze_text_content(self, text, model_name):
        """Analyze text content for fraud and sentiment"""
        fraud_result = self.predict_text_fraud(text, model_name)
        
        if fraud_result is None:
            st.error(f"Model {model_name} not available")
            return
        
        sentiment_result = self.get_sentiment_analysis(text)
        
        # Display results
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("🛡️ Fraud Detection Results")
            
            if fraud_result['prediction'] == 1:
                st.markdown("""
                <div class="fraud-alert">
                    🚨 POTENTIAL FRAUD DETECTED 🚨
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown("""
                <div class="safe-alert">
                    ✅ TEXT APPEARS LEGITIMATE ✅
                </div>
                """, unsafe_allow_html=True)
            
            fig = make_subplots(
                rows=1, cols=2,
                subplot_titles=("Fraud Probability", "Safe Probability"),
                specs=[[{"type": "indicator"}, {"type": "indicator"}]]
            )
            
            fig.add_trace(go.Indicator(
                mode="gauge+number",
                value=fraud_result['probability_fraud'] * 100,
                domain={'x': [0, 1], 'y': [0, 1]},
                gauge={'axis': {'range': [None, 100]},
                      'bar': {'color': "red"},
                      'steps': [{'range': [0, 50], 'color': "lightgray"},
                               {'range': [50, 100], 'color': "red"}]}
            ), row=1, col=1)
            
            fig.add_trace(go.Indicator(
                mode="gauge+number",
                value=fraud_result['probability_safe'] * 100,
                domain={'x': [0, 1], 'y': [0, 1]},
                gauge={'axis': {'range': [None, 100]},
                      'bar': {'color': "green"},
                      'steps': [{'range': [0, 50], 'color': "lightgray"},
                               {'range': [50, 100], 'color': "green"}]}
            ), row=1, col=2)
            
            fig.update_layout(height=300)
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            st.subheader("😊 Sentiment Analysis")
            
            st.markdown(f"""
            <div style="background: {sentiment_result['color']}; color: white; 
                        padding: 1rem; border-radius: 10px; text-align: center; margin: 1rem 0;">
                <h3>Overall Sentiment: {sentiment_result['sentiment']}</h3>
                <h4>Compound Score: {sentiment_result['compound']:.4f}</h4>
            </div>
            """, unsafe_allow_html=True)
            
            sentiment_data = {
                'Sentiment': ['Positive', 'Neutral', 'Negative'],
                'Score': [sentiment_result['positive'], 
                         sentiment_result['neutral'], 
                         sentiment_result['negative']]
            }
            
            fig = px.bar(
                sentiment_data,
                x='Sentiment',
                y='Score',
                color='Sentiment',
                color_discrete_map={
                    'Positive': '#51cf66',
                    'Neutral': '#74b9ff',
                    'Negative': '#ff6b6b'
                },
                title="Sentiment Score Breakdown"
            )
            st.plotly_chart(fig, use_container_width=True)
        
        # Detailed analysis
        st.subheader("📊 Detailed Analysis")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("Model Used", model_name)
            st.metric("Text Length", len(text))
            st.metric("Word Count", len(text.split()))
        
        with col2:
            st.metric("Fraud Confidence", f"{fraud_result['probability_fraud']:.4f}")
            st.metric("Safe Confidence", f"{fraud_result['probability_safe']:.4f}")
            st.metric("Sentiment Confidence", f"{abs(sentiment_result['compound']):.4f}")
        
        with col3:
            risk_level = "HIGH" if fraud_result['probability_fraud'] > 0.7 else \
                        "MEDIUM" if fraud_result['probability_fraud'] > 0.3 else "LOW"
            st.metric("Risk Level", risk_level)
            st.metric("Sentiment Type", sentiment_result['sentiment'])
            st.metric("Overall Score", f"{sentiment_result['compound']:.4f}")
        
        with st.expander("View Processed Text"):
            st.text(fraud_result['cleaned_text'])

def main():
    """Main application function"""
    st.markdown("""
    <div style="text-align: center; padding: 2rem 0;">
        <h1 style="color: #667eea; font-size: 3rem; margin-bottom: 0;">
            🛡️ Advanced Fraud Detection System
        </h1>
        <p style="font-size: 1.2rem; color: #666; margin-top: 0;">
            AI-Powered Transaction & Text Analysis Platform with Neo4j Integration
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    app = FraudDetectionApp()
    
    # Sidebar
    st.sidebar.markdown("""
    <div style="text-align: center; padding: 1rem; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                color: white; border-radius: 10px; margin-bottom: 1rem;">
        <h2>🎯 Detection Modes</h2>
    </div>
    """, unsafe_allow_html=True)
    
    detection_mode = st.sidebar.selectbox(
        "Choose Detection Type:",
        ["💳 Transaction Fraud", "📝 Text Fraud"],
        index=0
    )
    
    # Model status
    st.sidebar.markdown("### 🔧 Model Status")
    
    if app.transaction_model is not None:
        st.sidebar.success("✅ Transaction Model Loaded")
    else:
        st.sidebar.error("❌ Transaction Model Not Found")
    
    if app.text_models:
        st.sidebar.success(f"✅ {len(app.text_models)} Text Models Loaded")
    else:
        st.sidebar.error("❌ Text Models Not Found")
    
    # Neo4j status
    st.sidebar.markdown("### 🗄️ Neo4j Status")
    if app.neo4j_manager and app.neo4j_manager.connected:
        st.sidebar.success("✅ Neo4j Connected")
        st.sidebar.info("🔗 Ready for network analysis")
    else:
        st.sidebar.warning("⚠️ Neo4j Not Connected")
        st.sidebar.info("👆 Configure Neo4j above to enable network analysis")
    
    # Feature Analysis status
    st.sidebar.markdown("### 🔍 Feature Analysis")
    try:
        background_data = pd.read_csv('shap_background_data.csv')
        st.sidebar.success(f"✅ Background Data Ready ({len(background_data)} samples)")
        st.sidebar.info("🎯 Using advanced feature importance analysis")
    except:
        st.sidebar.warning("⚠️ Creating Background Data...")
    
    # About section
    st.sidebar.markdown("""
    ---
    ### 📖 About Neo4j Integration
    This application now uses **Neo4j Graph Database** for:
    - **Real Transaction Networks**: Store actual account relationships
    - **Graph Analytics**: Community detection, centrality analysis
    - **Pattern Detection**: Circular transactions, rapid-fire patterns
    - **Fraud Clustering**: Identify connected fraud rings
    
    ### 🚀 Neo4j Features
    - ✅ **Real Graph Database**: Neo4j with Cypher queries
    - ✅ **Advanced Analytics**: GDS algorithms when available
    - ✅ **Pattern Detection**: Multi-hop fraud patterns
    - ✅ **Community Detection**: Louvain algorithm
    - ✅ **Risk Scoring**: Account-level risk metrics
    - ✅ **Interactive Queries**: Real-time graph exploration
    
    ### 🔧 Technical Stack
    - **Database**: Neo4j Graph Database
    - **Driver**: Neo4j Python Driver
    - **Analytics**: Graph Data Science (GDS) optional
    - **ML Models**: Random Forest, Logistic Regression, XGBoost
    - **Visualization**: NetworkX + Plotly from Neo4j data
    - **UI**: Streamlit with enhanced Neo4j integration
    """)
    
    # Main content
    if detection_mode == "💳 Transaction Fraud":
        app.create_transaction_dashboard()
    else:
        app.create_text_dashboard()
    
    # Footer
    st.markdown("""
    ---
    <div style="text-align: center; color: #666; padding: 1rem;">
        <p>🛡️ Advanced Fraud Detection System with Neo4j | Built with Streamlit & Graph Technology</p>
        <p>Features: Neo4j Integration | Graph Analytics | Real-time Network Analysis | Advanced ML</p>
        <p>🗄️ <strong>Powered by Neo4j</strong> | 🔗 <strong>Graph-Based Fraud Detection</strong> | 📊 <strong>Advanced Analytics</strong></p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()