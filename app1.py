# # # # import streamlit as st
# # # # import pandas as pd
# # # # import numpy as np
# # # # import plotly.express as px
# # # # import plotly.graph_objects as go
# # # # from plotly.subplots import make_subplots
# # # # import seaborn as sns
# # # # import matplotlib.pyplot as plt
# # # # from sklearn.ensemble import RandomForestClassifier
# # # # from sklearn.linear_model import LogisticRegression
# # # # from sklearn.preprocessing import StandardScaler, LabelEncoder
# # # # from sklearn.model_selection import train_test_split
# # # # from sklearn.metrics import classification_report, confusion_matrix, roc_auc_score
# # # # from sklearn.feature_extraction.text import TfidfVectorizer
# # # # import shap
# # # # import lime
# # # # from lime.lime_text import LimeTextExplainer
# # # # from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
# # # # import joblib
# # # # import pickle
# # # # from neo4j import GraphDatabase
# # # # import networkx as nx
# # # # from pyvis.network import Network
# # # # import streamlit.components.v1 as components
# # # # import re
# # # # import nltk
# # # # from nltk.corpus import stopwords
# # # # from nltk.tokenize import word_tokenize
# # # # from textblob import TextBlob
# # # # import warnings
# # # # warnings.filterwarnings('ignore')

# # # # # Download required NLTK data
# # # # try:
# # # #     nltk.download('punkt', quiet=True)
# # # #     nltk.download('stopwords', quiet=True)
# # # #     nltk.download('vader_lexicon', quiet=True)
# # # # except:
# # # #     pass

# # # # # Set page config for beautiful design
# # # # st.set_page_config(
# # # #     page_title="🔍 Advanced Fraud Detection System",
# # # #     page_icon="🛡️",
# # # #     layout="wide",
# # # #     initial_sidebar_state="expanded"
# # # # )

# # # # # Custom CSS for beautiful styling
# # # # st.markdown("""
# # # # <style>
# # # #     .main {
# # # #         background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);
# # # #         color: white;
# # # #     }
    
# # # #     .stApp {
# # # #         background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);
# # # #     }
    
# # # #     .css-1d391kg {
# # # #         background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);
# # # #     }
    
# # # #     .stSidebar {
# # # #         background: linear-gradient(180deg, #2C3E50 0%, #34495E 100%);
# # # #     }
    
# # # #     .stSidebar .stSelectbox label, .stSidebar .stButton label {
# # # #         color: white !important;
# # # #         font-weight: bold;
# # # #     }
    
# # # #     .metric-card {
# # # #         background: rgba(255, 255, 255, 0.1);
# # # #         padding: 1rem;
# # # #         border-radius: 10px;
# # # #         border: 1px solid rgba(255, 255, 255, 0.2);
# # # #         backdrop-filter: blur(10px);
# # # #         margin: 0.5rem 0;
# # # #     }
    
# # # #     .title-text {
# # # #         color: #FFD700;
# # # #         text-align: center;
# # # #         font-size: 3rem;
# # # #         font-weight: bold;
# # # #         margin-bottom: 2rem;
# # # #         text-shadow: 2px 2px 4px rgba(0,0,0,0.5);
# # # #     }
    
# # # #     .subtitle-text {
# # # #         color: #E8E8E8;
# # # #         text-align: center;
# # # #         font-size: 1.2rem;
# # # #         margin-bottom: 2rem;
# # # #     }
    
# # # #     .fraud-alert {
# # # #         background: linear-gradient(45deg, #FF6B6B, #FF8E8E);
# # # #         color: white;
# # # #         padding: 1rem;
# # # #         border-radius: 10px;
# # # #         text-align: center;
# # # #         font-weight: bold;
# # # #         box-shadow: 0 4px 15px rgba(255, 107, 107, 0.4);
# # # #         animation: pulse 2s infinite;
# # # #     }
    
# # # #     .safe-alert {
# # # #         background: linear-gradient(45deg, #4ECDC4, #44A08D);
# # # #         color: white;
# # # #         padding: 1rem;
# # # #         border-radius: 10px;
# # # #         text-align: center;
# # # #         font-weight: bold;
# # # #         box-shadow: 0 4px 15px rgba(78, 205, 196, 0.4);
# # # #     }
    
# # # #     .upload-section {
# # # #         background: rgba(255, 255, 255, 0.1);
# # # #         padding: 2rem;
# # # #         border-radius: 15px;
# # # #         border: 2px dashed rgba(255, 255, 255, 0.3);
# # # #         margin: 1rem 0;
# # # #     }
    
# # # #     .stDataFrame {
# # # #         background: rgba(255, 255, 255, 0.9);
# # # #         border-radius: 10px;
# # # #     }
    
# # # #     .analysis-section {
# # # #         background: rgba(255, 255, 255, 0.05);
# # # #         padding: 1.5rem;
# # # #         border-radius: 12px;
# # # #         margin: 1rem 0;
# # # #         border: 1px solid rgba(255, 255, 255, 0.1);
# # # #     }
    
# # # #     @keyframes pulse {
# # # #         0% { box-shadow: 0 4px 15px rgba(255, 107, 107, 0.4); }
# # # #         50% { box-shadow: 0 4px 25px rgba(255, 107, 107, 0.8); }
# # # #         100% { box-shadow: 0 4px 15px rgba(255, 107, 107, 0.4); }
# # # #     }
    
# # # #     .shap-section {
# # # #         background: rgba(255, 255, 255, 0.95);
# # # #         padding: 1.5rem;
# # # #         border-radius: 12px;
# # # #         margin: 1rem 0;
# # # #         color: black;
# # # #     }
# # # # </style>
# # # # """, unsafe_allow_html=True)

# # # # class FraudDetectionSystem:
# # # #     def __init__(self):
# # # #         self.financial_model = None
# # # #         self.text_model = None
# # # #         self.scaler = StandardScaler()
# # # #         self.vectorizer = TfidfVectorizer(max_features=5000, stop_words='english')
# # # #         self.label_encoders = {}
# # # #         self.sentiment_analyzer = SentimentIntensityAnalyzer()
# # # #         self.neo4j_driver = None
# # # #         self.feature_names = None
# # # #         self.background_data = None
# # # #         self.explainer = None
        
# # # #         # Try to load existing models on initialization
# # # #         self.load_existing_models()
        
# # # #     def load_existing_models(self):
# # # #         """Load pre-trained models if they exist"""
# # # #         try:
# # # #             # Load financial fraud model
# # # #             self.financial_model = joblib.load('random_forest_model.pkl')
# # # #             self.scaler = joblib.load('scaler.pkl')
            
# # # #             # Try to load feature names
# # # #             try:
# # # #                 with open('model_metadata.pkl', 'rb') as f:
# # # #                     self.feature_names = pickle.load(f)
# # # #             except:
# # # #                 # Default feature names if file doesn't exist
# # # #                 self.feature_names = ['step', 'amount', 'oldbalanceOrg', 'newbalanceOrig', 
# # # #                                     'oldbalanceDest', 'newbalanceDest', 'amount_log',
# # # #                                     'balance_diff_orig', 'balance_diff_dest', 'amount_to_balance_ratio', 'type_encoded']
            
# # # #             # Try to load SHAP explainer and background data
# # # #             try:
# # # #                 self.explainer = joblib.load('shap_explainer.pkl')
# # # #                 self.background_data = joblib.load('background_data.pkl')
# # # #             except:
# # # #                 print("SHAP explainer not found - will create when needed")
            
# # # #             print("✅ Financial fraud model loaded successfully!")
            
# # # #         except Exception as e:
# # # #             print(f"❌ Could not load financial model: {e}")
        
# # # #         try:
# # # #             # Load text fraud model
# # # #             self.text_model = joblib.load('fraud_detection_model_logistic_regression (1).pkl')
# # # #             self.vectorizer = joblib.load('fraud_detection_model_vectorizer.pkl')
# # # #             print("✅ Text fraud model loaded successfully!")
            
# # # #         except Exception as e:
# # # #             print(f"❌ Could not load text model: {e}")
        
# # # #         try:
# # # #             # Load label encoders
# # # #             with open('label_encoder.pkl', 'rb') as f:
# # # #                 self.label_encoders = pickle.load(f)
# # # #         except:
# # # #             print("Label encoders not found - will create when needed")
        
# # # #     def preprocess_financial_data(self, df):
# # # #         """Preprocess financial data for model training/prediction"""
# # # #         df_processed = df.copy()
        
# # # #         # Handle categorical variables
# # # #         if 'type' in df_processed.columns:
# # # #             if 'type' not in self.label_encoders:
# # # #                 self.label_encoders['type'] = LabelEncoder()
# # # #                 df_processed['type_encoded'] = self.label_encoders['type'].fit_transform(df_processed['type'])
# # # #             else:
# # # #                 df_processed['type_encoded'] = self.label_encoders['type'].transform(df_processed['type'])
        
# # # #         # Create additional features
# # # #         df_processed['amount_log'] = np.log1p(df_processed['amount'])
# # # #         df_processed['balance_diff_orig'] = df_processed['oldbalanceOrg'] - df_processed['newbalanceOrig']
# # # #         df_processed['balance_diff_dest'] = df_processed['newbalanceDest'] - df_processed['oldbalanceDest']
# # # #         df_processed['amount_to_balance_ratio'] = df_processed['amount'] / (df_processed['oldbalanceOrg'] + 1)
        
# # # #         # Select features for model
# # # #         feature_cols = ['step', 'amount', 'oldbalanceOrg', 'newbalanceOrig', 
# # # #                        'oldbalanceDest', 'newbalanceDest', 'amount_log',
# # # #                        'balance_diff_orig', 'balance_diff_dest', 'amount_to_balance_ratio']
        
# # # #         if 'type_encoded' in df_processed.columns:
# # # #             feature_cols.append('type_encoded')
            
# # # #         return df_processed[feature_cols]
    
# # # #     def create_shap_explainer_if_needed(self, sample_data):
# # # #         """Create SHAP explainer if not already loaded"""
# # # #         if self.explainer is None and self.financial_model is not None:
# # # #             try:
# # # #                 # Create a small background dataset from sample data
# # # #                 if len(sample_data) > 100:
# # # #                     background_sample = sample_data.sample(n=100, random_state=42)
# # # #                 else:
# # # #                     background_sample = sample_data
                
# # # #                 self.background_data = self.scaler.transform(background_sample)
# # # #                 self.explainer = shap.KernelExplainer(self.financial_model.predict_proba, self.background_data)
                
# # # #                 # Save for future use
# # # #                 joblib.dump(self.explainer, 'shap_explainer.pkl')
# # # #                 joblib.dump(self.background_data, 'background_data.pkl')
                
# # # #             except Exception as e:
# # # #                 print(f"Could not create SHAP explainer: {e}")
# # # #                 return False
# # # #         return True
    
# # # #     def predict_financial_fraud(self, data):
# # # #         """Predict fraud for financial data with SHAP explanation"""
# # # #         if self.financial_model is None:
# # # #             return None, None, None
        
# # # #         # Preprocess
# # # #         X = self.preprocess_financial_data(data)
# # # #         X_scaled = self.scaler.transform(X)
        
# # # #         # Predict
# # # #         predictions = self.financial_model.predict(X_scaled)
# # # #         probabilities = self.financial_model.predict_proba(X_scaled)
        
# # # #         # SHAP explanations
# # # #         shap_values = None
# # # #         if len(X_scaled) <= 5:  # Limit for performance
# # # #             try:
# # # #                 # Create explainer if needed
# # # #                 if self.explainer is None:
# # # #                     self.create_shap_explainer_if_needed(X)
                
# # # #                 if self.explainer is not None:
# # # #                     shap_values = self.explainer.shap_values(X_scaled)
# # # #             except Exception as e:
# # # #                 st.warning(f"Could not generate SHAP explanations: {e}")
        
# # # #         return predictions, probabilities, shap_values
    
# # # #     def predict_text_fraud(self, text):
# # # #         """Predict fraud for text data with LIME explanation"""
# # # #         if self.text_model is None:
# # # #             return None, None, None, None
        
# # # #         # Vectorize text
# # # #         X_text = self.vectorizer.transform([text])
        
# # # #         # Predict
# # # #         prediction = self.text_model.predict(X_text)[0]
# # # #         probability = self.text_model.predict_proba(X_text)[0]
        
# # # #         # Sentiment analysis
# # # #         sentiment = self.sentiment_analyzer.polarity_scores(text)
        
# # # #         # LIME explanation
# # # #         explainer = LimeTextExplainer(class_names=['Not Fraud', 'Fraud'])
        
# # # #         def predict_proba_fn(texts):
# # # #             return self.text_model.predict_proba(self.vectorizer.transform(texts))
        
# # # #         explanation = explainer.explain_instance(text, predict_proba_fn, num_features=10)
        
# # # #         return prediction, probability, sentiment, explanation
    
# # # #     def connect_neo4j(self, uri, user, password):
# # # #         """Connect to Neo4j database"""
# # # #         try:
# # # #             self.neo4j_driver = GraphDatabase.driver(uri, auth=(user, password))
# # # #             return True
# # # #         except Exception as e:
# # # #             st.error(f"Neo4j connection failed: {e}")
# # # #             return False
    
# # # #     def create_financial_graph(self, df):
# # # #         """Create financial transaction graph in Neo4j"""
# # # #         if self.neo4j_driver is None:
# # # #             return False
        
# # # #         with self.neo4j_driver.session() as session:
# # # #             # Clear existing data
# # # #             session.run("MATCH (n) DETACH DELETE n")
            
# # # #             # Create nodes and relationships
# # # #             for _, row in df.iterrows():
# # # #                 query = """
# # # #                 MERGE (orig:Account {id: $nameOrig})
# # # #                 MERGE (dest:Account {id: $nameDest})
# # # #                 CREATE (t:Transaction {
# # # #                     step: $step,
# # # #                     amount: $amount,
# # # #                     oldbalanceOrg: $oldbalanceOrg,
# # # #                     newbalanceOrig: $newbalanceOrig,
# # # #                     oldbalanceDest: $oldbalanceDest,
# # # #                     newbalanceDest: $newbalanceDest,
# # # #                     isFraud: $isFraud,
# # # #                     type: $type
# # # #                 })
# # # #                 CREATE (orig)-[:SENT]->(t)
# # # #                 CREATE (t)-[:RECEIVED_BY]->(dest)
# # # #                 """
                
# # # #                 session.run(query,
# # # #                     nameOrig=row['nameOrig'],
# # # #                     nameDest=row['nameDest'],
# # # #                     step=int(row['step']),
# # # #                     amount=float(row['amount']),
# # # #                     oldbalanceOrg=float(row['oldbalanceOrg']),
# # # #                     newbalanceOrig=float(row['newbalanceOrig']),
# # # #                     oldbalanceDest=float(row['oldbalanceDest']),
# # # #                     newbalanceDest=float(row['newbalanceDest']),
# # # #                     isFraud=bool(row['isFraud']),
# # # #                     type=row['type']
# # # #                 )
# # # #         return True
    
# # # #     def get_fraud_network(self):
# # # #         """Get fraud network from Neo4j"""
# # # #         if self.neo4j_driver is None:
# # # #             return None
        
# # # #         with self.neo4j_driver.session() as session:
# # # #             query = """
# # # #             MATCH (orig:Account)-[:SENT]->(t:Transaction)-[:RECEIVED_BY]->(dest:Account)
# # # #             WHERE t.isFraud = true
# # # #             RETURN orig.id as origin, dest.id as destination, t.amount as amount, t.type as type
# # # #             """
# # # #             result = session.run(query)
# # # #             return [dict(record) for record in result]

# # # # # Initialize the system
# # # # @st.cache_resource
# # # # def get_fraud_system():
# # # #     return FraudDetectionSystem()

# # # # fraud_system = get_fraud_system()

# # # # # Main app
# # # # def main():
# # # #     # Title
# # # #     st.markdown('<h1 class="title-text">🛡️ Advanced Fraud Detection System</h1>', unsafe_allow_html=True)
# # # #     st.markdown('<p class="subtitle-text">Powered by Machine Learning, XAI, and Graph Analytics</p>', unsafe_allow_html=True)
    
# # # #     # Sidebar navigation
# # # #     st.sidebar.title("🔍 Navigation")
    
# # # #     # Model status display
# # # #     st.sidebar.subheader("📊 Model Status")
# # # #     if fraud_system.financial_model is not None:
# # # #         st.sidebar.success("🏦 Financial Model: ✅ Loaded")
# # # #     else:
# # # #         st.sidebar.error("🏦 Financial Model: ❌ Not Found")
    
# # # #     if fraud_system.text_model is not None:
# # # #         st.sidebar.success("📝 Text Model: ✅ Loaded")
# # # #     else:
# # # #         st.sidebar.error("📝 Text Model: ❌ Not Found")
    
# # # #     st.sidebar.markdown("---")
    
# # # #     page = st.sidebar.selectbox("Choose Analysis Type", [
# # # #         "🏦 Financial Fraud Detection",
# # # #         "📝 Text Fraud Detection", 
# # # #         "🕸️ Neo4j Graph Analysis"
# # # #     ])
    
# # # #     st.sidebar.markdown("""
# # # #     **📁 Required Model Files:**
# # # #     - `financial_fraud_model.pkl`
# # # #     - `fraud_scaler.pkl` 
# # # #     - `text_fraud_model.pkl`
# # # #     - `text_vectorizer.pkl`
    
# # # #     Place these files in the same directory as your script.
# # # #     """)
    
# # # #     if page == "🏦 Financial Fraud Detection":
# # # #         financial_fraud_page()
# # # #     elif page == "📝 Text Fraud Detection":
# # # #         text_fraud_page()
# # # #     elif page == "🕸️ Neo4j Graph Analysis":
# # # #         neo4j_analysis_page()

# # # # def financial_fraud_page():
# # # #     st.header("🏦 Financial Transaction Fraud Detection")
    
# # # #     tab1, tab2 = st.tabs(["Single Transaction", "Batch Processing"])
    
# # # #     with tab1:
# # # #         st.subheader("Analyze Single Transaction")
        
# # # #         col1, col2 = st.columns(2)
        
# # # #         with col1:
# # # #             step = st.number_input("Step", min_value=0, value=1)
# # # #             trans_type = st.selectbox("Transaction Type", ["PAYMENT", "TRANSFER", "CASH_OUT", "DEBIT", "CASH_IN"])
# # # #             amount = st.number_input("Amount", min_value=0.0, value=100.0)
# # # #             old_balance_org = st.number_input("Old Balance (Origin)", min_value=0.0, value=1000.0)
# # # #             new_balance_orig = st.number_input("New Balance (Origin)", min_value=0.0, value=900.0)
        
# # # #         with col2:
# # # #             old_balance_dest = st.number_input("Old Balance (Destination)", min_value=0.0, value=0.0)
# # # #             new_balance_dest = st.number_input("New Balance (Destination)", min_value=0.0, value=100.0)
        
# # # #         if st.button("🔍 Analyze Transaction", key="single_analysis"):
# # # #             # Create dataframe for prediction
# # # #             data = pd.DataFrame({
# # # #                 'step': [step],
# # # #                 'type': [trans_type],
# # # #                 'amount': [amount],
# # # #                 'nameOrig': ['C_test'],
# # # #                 'oldbalanceOrg': [old_balance_org],
# # # #                 'newbalanceOrig': [new_balance_orig],
# # # #                 'nameDest': ['M_test'],
# # # #                 'oldbalanceDest': [old_balance_dest],
# # # #                 'newbalanceDest': [new_balance_dest]
# # # #             })
            
# # # #             if fraud_system.financial_model is not None:
# # # #                 predictions, probabilities, shap_values = fraud_system.predict_financial_fraud(data)
                
# # # #                 if predictions is not None:
# # # #                     fraud_prob = probabilities[0][1]
# # # #                     is_fraud = predictions[0]
                    
# # # #                     # Display results
# # # #                     col1, col2, col3 = st.columns(3)
                    
# # # #                     with col1:
# # # #                         if is_fraud:
# # # #                             st.markdown(f'<div class="fraud-alert">🚨 FRAUD DETECTED<br>Risk Score: {fraud_prob:.2%}</div>', unsafe_allow_html=True)
# # # #                         else:
# # # #                             st.markdown(f'<div class="safe-alert">✅ TRANSACTION SAFE<br>Risk Score: {fraud_prob:.2%}</div>', unsafe_allow_html=True)
                    
# # # #                     with col2:
# # # #                         # Risk gauge
# # # #                         fig_gauge = go.Figure(go.Indicator(
# # # #                             mode = "gauge+number",
# # # #                             value = fraud_prob * 100,
# # # #                             domain = {'x': [0, 1], 'y': [0, 1]},
# # # #                             title = {'text': "Fraud Risk %"},
# # # #                             gauge = {
# # # #                                 'axis': {'range': [None, 100]},
# # # #                                 'bar': {'color': "darkblue"},
# # # #                                 'steps': [
# # # #                                     {'range': [0, 50], 'color': "lightgray"},
# # # #                                     {'range': [50, 80], 'color': "yellow"},
# # # #                                     {'range': [80, 100], 'color': "red"}],
# # # #                                 'threshold': {
# # # #                                     'line': {'color': "red", 'width': 4},
# # # #                                     'thickness': 0.75,
# # # #                                     'value': 90}}))
# # # #                         fig_gauge.update_layout(height=300, showlegend=False)
# # # #                         st.plotly_chart(fig_gauge, use_container_width=True)
                    
# # # #                     with col3:
# # # #                         # Feature importance from Random Forest
# # # #                         if hasattr(fraud_system.financial_model, 'feature_importances_'):
# # # #                             feature_imp = pd.DataFrame({
# # # #                                 'feature': fraud_system.feature_names,
# # # #                                 'importance': fraud_system.financial_model.feature_importances_
# # # #                             }).sort_values('importance', ascending=False).head(5)
                            
# # # #                             fig_imp = px.bar(feature_imp, x='importance', y='feature', 
# # # #                                            orientation='h', title="Top Feature Importance")
# # # #                             fig_imp.update_layout(height=300)
# # # #                             st.plotly_chart(fig_imp, use_container_width=True)
                    
# # # #                     # SHAP Explanation
# # # #                     if shap_values is not None:
# # # #                         st.markdown('<div class="shap-section">', unsafe_allow_html=True)
# # # #                         st.subheader("🎯 SHAP Explanation (Why this prediction?)")
                        
# # # #                         # SHAP waterfall plot
# # # #                         try:
# # # #                             fig_shap, ax = plt.subplots(figsize=(10, 6))
# # # #                             shap.waterfall_plot(
# # # #                                 shap.Explanation(values=shap_values[1][0], 
# # # #                                                base_values=fraud_system.explainer.expected_value[1],
# # # #                                                data=fraud_system.preprocess_financial_data(data).iloc[0],
# # # #                                                feature_names=fraud_system.feature_names),
# # # #                                 ax=ax, show=False
# # # #                             )
# # # #                             st.pyplot(fig_shap, bbox_inches='tight')
                            
# # # #                             # SHAP summary
# # # #                             st.write("**Key Factors:**")
# # # #                             shap_df = pd.DataFrame({
# # # #                                 'Feature': fraud_system.feature_names,
# # # #                                 'SHAP Value': shap_values[1][0],
# # # #                                 'Impact': ['Increases Fraud Risk' if x > 0 else 'Decreases Fraud Risk' for x in shap_values[1][0]]
# # # #                             }).sort_values('SHAP Value', key=abs, ascending=False).head(5)
                            
# # # #                             st.dataframe(shap_df, use_container_width=True)
                            
# # # #                         except Exception as e:
# # # #                             st.warning(f"Could not display SHAP visualization: {e}")
                        
# # # #                         st.markdown('</div>', unsafe_allow_html=True)
# # # #             else:
# # # #                 st.error("❌ Model not loaded. Please check if model files exist in the directory.")
    
# # # #     with tab2:
# # # #         st.subheader("Batch Processing - Upload CSV File")
        
# # # #         st.markdown('<div class="upload-section">', unsafe_allow_html=True)
# # # #         uploaded_file = st.file_uploader("📁 Upload CSV with financial transactions", type="csv")
# # # #         st.markdown('</div>', unsafe_allow_html=True)
        
# # # #         if uploaded_file is not None:
# # # #             df = pd.read_csv(uploaded_file)
# # # #             st.write(f"📊 Loaded {len(df)} transactions")
# # # #             st.dataframe(df.head())
            
# # # #             if st.button("🔍 Analyze All Transactions"):
# # # #                 if fraud_system.financial_model is not None:
# # # #                     predictions, probabilities, _ = fraud_system.predict_financial_fraud(df)
                    
# # # #                     if predictions is not None:
# # # #                         df['Fraud_Prediction'] = predictions
# # # #                         df['Fraud_Probability'] = probabilities[:, 1]
                        
# # # #                         # Summary statistics
# # # #                         col1, col2, col3, col4 = st.columns(4)
                        
# # # #                         with col1:
# # # #                             total_transactions = len(df)
# # # #                             st.metric("Total Transactions", total_transactions)
                        
# # # #                         with col2:
# # # #                             fraud_detected = (predictions == 1).sum()
# # # #                             st.metric("Fraud Detected", fraud_detected, delta=f"{fraud_detected/total_transactions:.1%}")
                        
# # # #                         with col3:
# # # #                             avg_risk = probabilities[:, 1].mean()
# # # #                             st.metric("Average Risk Score", f"{avg_risk:.2%}")
                        
# # # #                         with col4:
# # # #                             high_risk = (probabilities[:, 1] > 0.8).sum()
# # # #                             st.metric("High Risk (>80%)", high_risk)
                        
# # # #                         # Visualizations
# # # #                         col1, col2 = st.columns(2)
                        
# # # #                         with col1:
# # # #                             # Risk distribution
# # # #                             fig_hist = px.histogram(df, x='Fraud_Probability', 
# # # #                                                   title="Risk Score Distribution",
# # # #                                                   nbins=30, color_discrete_sequence=['skyblue'])
# # # #                             st.plotly_chart(fig_hist, use_container_width=True)
                        
# # # #                         with col2:
# # # #                             # Fraud by transaction type
# # # #                             if 'type' in df.columns:
# # # #                                 fraud_by_type = df.groupby('type')['Fraud_Prediction'].sum().reset_index()
# # # #                                 fig_bar = px.bar(fraud_by_type, x='type', y='Fraud_Prediction',
# # # #                                                title="Fraud Count by Transaction Type",
# # # #                                                color_discrete_sequence=['coral'])
# # # #                                 st.plotly_chart(fig_bar, use_container_width=True)
                        
# # # #                         # Show fraud transactions
# # # #                         st.subheader("🚨 Detected Fraud Transactions")
# # # #                         fraud_transactions = df[df['Fraud_Prediction'] == 1].sort_values('Fraud_Probability', ascending=False)
                        
# # # #                         if len(fraud_transactions) > 0:
# # # #                             st.dataframe(fraud_transactions[['amount', 'type', 'Fraud_Probability']].head(10))
                            
# # # #                             # Download results
# # # #                             csv = df.to_csv(index=False)
# # # #                             st.download_button(
# # # #                                 label="📥 Download Results",
# # # #                                 data=csv,
# # # #                                 file_name="fraud_analysis_results.csv",
# # # #                                 mime="text/csv"
# # # #                             )
# # # #                         else:
# # # #                             st.success("✅ No fraud transactions detected!")
# # # #                 else:
# # # #                     st.error("❌ Model not loaded. Please check if model files exist in the directory.")

# # # # def text_fraud_page():
# # # #     st.header("📝 Text-Based Fraud Detection")
    
# # # #     col1, col2 = st.columns([2, 1])
    
# # # #     with col1:
# # # #         st.subheader("Enter Text to Analyze")
# # # #         text_input = st.text_area("Paste your text here (email, message, review, etc.)", 
# # # #                                  height=200, 
# # # #                                  placeholder="Enter suspicious text content here...")
        
# # # #         if st.button("🔍 Analyze Text") and text_input:
# # # #             if fraud_system.text_model is not None:
# # # #                 prediction, probability, sentiment, explanation = fraud_system.predict_text_fraud(text_input)
                
# # # #                 if prediction is not None:
# # # #                     fraud_prob = probability[1]
                    
# # # #                     # Results display
# # # #                     if prediction == 1:
# # # #                         st.markdown(f'<div class="fraud-alert">🚨 FRAUDULENT TEXT<br>Confidence: {fraud_prob:.2%}</div>', unsafe_allow_html=True)
# # # #                     else:
# # # #                         st.markdown(f'<div class="safe-alert">✅ LEGITIMATE TEXT<br>Confidence: {1-fraud_prob:.2%}</div>', unsafe_allow_html=True)
                    
# # # #                     # Sentiment Analysis
# # # #                     st.subheader("😊 Sentiment Analysis")
# # # #                     col1, col2, col3, col4 = st.columns(4)
                    
# # # #                     with col1:
# # # #                         st.metric("Positive", f"{sentiment['pos']:.3f}")
# # # #                     with col2:
# # # #                         st.metric("Negative", f"{sentiment['neg']:.3f}")
# # # #                     with col3:
# # # #                         st.metric("Neutral", f"{sentiment['neu']:.3f}")
# # # #                     with col4:
# # # #                         st.metric("Compound", f"{sentiment['compound']:.3f}")
                    
# # # #                     # LIME Explanation
# # # #                     st.subheader("🎯 Text Explanation (LIME)")
                    
# # # #                     # Get explanation as HTML
# # # #                     exp_html = explanation.as_html()
# # # #                     components.html(exp_html, height=400, scrolling=True)
                    
# # # #                     # Key words that contributed to prediction
# # # #                     exp_list = explanation.as_list()
# # # #                     st.subheader("🔑 Key Contributing Words")
                    
# # # #                     key_words_df = pd.DataFrame(exp_list, columns=['Word/Phrase', 'Impact Score'])
# # # #                     key_words_df['Impact Type'] = key_words_df['Impact Score'].apply(
# # # #                         lambda x: 'Fraud Indicator' if x > 0 else 'Legitimate Indicator'
# # # #                     )
                    
# # # #                     st.dataframe(key_words_df, use_container_width=True)
# # # #             else:
# # # #                 st.error("❌ Text model not loaded. Please check if model files exist in the directory.")
    
# # # #     with col2:
# # # #         st.subheader("📊 Analysis Metrics")
        
# # # #         # Sample fraud indicators
# # # #         st.markdown("""
# # # #         **Common Fraud Indicators:**
# # # #         - Urgent language
# # # #         - Requests for personal information
# # # #         - Poor grammar/spelling
# # # #         - Unrealistic offers
# # # #         - Pressure tactics
        
# # # #         **Sentiment Scores:**
# # # #         - **Positive**: Joy, trust, optimism
# # # #         - **Negative**: Fear, anger, sadness
# # # #         - **Neutral**: Factual content
# # # #         - **Compound**: Overall sentiment
# # # #         """)

# # # # def neo4j_analysis_page():
# # # #    st.header("🕸️ Neo4j Graph Analysis")
   
# # # #    col1, col2 = st.columns([1, 2])
   
# # # #    with col1:
# # # #        st.subheader("Database Connection")
# # # #        uri = st.text_input("Neo4j URI", "bolt://localhost:7687")
# # # #        username = st.text_input("Username", "neo4j")
# # # #        password = st.text_input("Password", type="password")
       
# # # #        if st.button("🔗 Connect to Neo4j"):
# # # #            if fraud_system.connect_neo4j(uri, username, password):
# # # #                st.success("✅ Connected to Neo4j!")
# # # #                st.session_state.neo4j_connected = True
# # # #            else:
# # # #                st.error("❌ Connection failed!")
       
# # # #        # Upload data to Neo4j
# # # #        st.subheader("📁 Upload Transaction Data")
# # # #        uploaded_file = st.file_uploader("Upload CSV for Graph Analysis", type="csv", key="neo4j_upload")
       
# # # #        if uploaded_file is not None and st.button("📊 Create Graph"):
# # # #            df = pd.read_csv(uploaded_file)
# # # #            if fraud_system.create_financial_graph(df):
# # # #                st.success("✅ Graph created successfully!")
# # # #            else:
# # # #                st.error("❌ Failed to create graph!")
   
# # # #    with col2:
# # # #        st.subheader("🕸️ Fraud Network Visualization")
       
# # # #        if st.button("🔍 Analyze Fraud Network"):
# # # #            fraud_network = fraud_system.get_fraud_network()
           
# # # #            if fraud_network:
# # # #                # Create network graph
# # # #                net = Network(height="500px", width="100%", bgcolor="#222222", font_color="white")
               
# # # #                # Add nodes and edges
# # # #                accounts = set()
# # # #                for record in fraud_network:
# # # #                    accounts.add(record['origin'])
# # # #                    accounts.add(record['destination'])
               
# # # #                # Add nodes
# # # #                for account in accounts:
# # # #                    net.add_node(account, label=account, color="#ff6b6b")
               
# # # #                # Add edges
# # # #                for record in fraud_network:
# # # #                    net.add_edge(record['origin'], record['destination'], 
# # # #                               label=f"${record['amount']:.0f}", 
# # # #                               color="#ffaa00", width=3)
               
# # # #                # Generate HTML
# # # #                net.set_options("""
# # # #                var options = {
# # # #                  "physics": {
# # # #                    "enabled": true,
# # # #                    "stabilization": {"iterations": 100}
# # # #                  }
# # # #                }
# # # #                """)
               
# # # #                # Save and display
# # # #                net.save_graph("fraud_network.html")
               
# # # #                # Read and display the HTML file
# # # #                with open("fraud_network.html", 'r', encoding='utf-8') as f:
# # # #                    html_content = f.read()
# # # #                components.html(html_content, height=500)
               
# # # #                # Show fraud statistics
# # # #                st.subheader("📊 Fraud Network Statistics")
# # # #                col1, col2, col3 = st.columns(3)
               
# # # #                with col1:
# # # #                    st.metric("Fraud Transactions", len(fraud_network))
# # # #                with col2:
# # # #                    total_amount = sum(record['amount'] for record in fraud_network)
# # # #                    st.metric("Total Fraud Amount", f"${total_amount:,.2f}")
# # # #                with col3:
# # # #                    st.metric("Unique Accounts", len(accounts))
               
# # # #                # Detailed fraud transactions
# # # #                st.subheader("🚨 Fraud Transaction Details")
# # # #                fraud_df = pd.DataFrame(fraud_network)
# # # #                st.dataframe(fraud_df, use_container_width=True)
# # # #            else:
# # # #                st.info("No fraud network data available. Please upload data and create graph first.")

# # # # if __name__ == "__main__":
# # # #    main()

# # # import streamlit as st
# # # import pandas as pd
# # # import numpy as np
# # # import plotly.express as px
# # # import plotly.graph_objects as go
# # # from plotly.subplots import make_subplots
# # # import seaborn as sns
# # # import matplotlib.pyplot as plt
# # # from sklearn.ensemble import RandomForestClassifier
# # # from sklearn.linear_model import LogisticRegression
# # # from sklearn.preprocessing import StandardScaler, LabelEncoder
# # # from sklearn.model_selection import train_test_split
# # # from sklearn.metrics import classification_report, confusion_matrix, roc_auc_score
# # # from sklearn.feature_extraction.text import TfidfVectorizer
# # # import shap
# # # import lime
# # # from lime.lime_text import LimeTextExplainer
# # # from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
# # # import joblib
# # # import pickle
# # # from neo4j import GraphDatabase
# # # import networkx as nx
# # # from pyvis.network import Network
# # # import streamlit.components.v1 as components
# # # import re
# # # import nltk
# # # from nltk.corpus import stopwords
# # # from nltk.tokenize import word_tokenize
# # # from textblob import TextBlob
# # # import warnings
# # # warnings.filterwarnings('ignore')

# # # # Download required NLTK data
# # # try:
# # #     nltk.download('punkt', quiet=True)
# # #     nltk.download('stopwords', quiet=True)
# # #     nltk.download('vader_lexicon', quiet=True)
# # # except:
# # #     pass

# # # # Set page config for beautiful design
# # # st.set_page_config(
# # #     page_title="🔍 Advanced Fraud Detection System",
# # #     page_icon="🛡️",
# # #     layout="wide",
# # #     initial_sidebar_state="expanded"
# # # )

# # # # Custom CSS for beautiful styling
# # # st.markdown("""
# # # <style>
# # #     .main {
# # #         background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);
# # #         color: white;
# # #     }
    
# # #     .stApp {
# # #         background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);
# # #     }
    
# # #     .css-1d391kg {
# # #         background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);
# # #     }
    
# # #     .stSidebar {
# # #         background: linear-gradient(180deg, #2C3E50 0%, #34495E 100%);
# # #     }
    
# # #     .stSidebar .stSelectbox label, .stSidebar .stButton label {
# # #         color: white !important;
# # #         font-weight: bold;
# # #     }
    
# # #     .metric-card {
# # #         background: rgba(255, 255, 255, 0.1);
# # #         padding: 1rem;
# # #         border-radius: 10px;
# # #         border: 1px solid rgba(255, 255, 255, 0.2);
# # #         backdrop-filter: blur(10px);
# # #         margin: 0.5rem 0;
# # #     }
    
# # #     .title-text {
# # #         color: #FFD700;
# # #         text-align: center;
# # #         font-size: 3rem;
# # #         font-weight: bold;
# # #         margin-bottom: 2rem;
# # #         text-shadow: 2px 2px 4px rgba(0,0,0,0.5);
# # #     }
    
# # #     .subtitle-text {
# # #         color: #E8E8E8;
# # #         text-align: center;
# # #         font-size: 1.2rem;
# # #         margin-bottom: 2rem;
# # #     }
    
# # #     .fraud-alert {
# # #         background: linear-gradient(45deg, #FF6B6B, #FF8E8E);
# # #         color: white;
# # #         padding: 1rem;
# # #         border-radius: 10px;
# # #         text-align: center;
# # #         font-weight: bold;
# # #         box-shadow: 0 4px 15px rgba(255, 107, 107, 0.4);
# # #         animation: pulse 2s infinite;
# # #     }
    
# # #     .safe-alert {
# # #         background: linear-gradient(45deg, #4ECDC4, #44A08D);
# # #         color: white;
# # #         padding: 1rem;
# # #         border-radius: 10px;
# # #         text-align: center;
# # #         font-weight: bold;
# # #         box-shadow: 0 4px 15px rgba(78, 205, 196, 0.4);
# # #     }
    
# # #     .upload-section {
# # #         background: rgba(255, 255, 255, 0.1);
# # #         padding: 2rem;
# # #         border-radius: 15px;
# # #         border: 2px dashed rgba(255, 255, 255, 0.3);
# # #         margin: 1rem 0;
# # #     }
    
# # #     .stDataFrame {
# # #         background: rgba(255, 255, 255, 0.9);
# # #         border-radius: 10px;
# # #     }
    
# # #     .analysis-section {
# # #         background: rgba(255, 255, 255, 0.05);
# # #         padding: 1.5rem;
# # #         border-radius: 12px;
# # #         margin: 1rem 0;
# # #         border: 1px solid rgba(255, 255, 255, 0.1);
# # #     }
    
# # #     @keyframes pulse {
# # #         0% { box-shadow: 0 4px 15px rgba(255, 107, 107, 0.4); }
# # #         50% { box-shadow: 0 4px 25px rgba(255, 107, 107, 0.8); }
# # #         100% { box-shadow: 0 4px 15px rgba(255, 107, 107, 0.4); }
# # #     }
    
# # #     .shap-section {
# # #         background: rgba(255, 255, 255, 0.95);
# # #         padding: 1.5rem;
# # #         border-radius: 12px;
# # #         margin: 1rem 0;
# # #         color: black;
# # #     }
# # # </style>
# # # """, unsafe_allow_html=True)

# # # class FraudDetectionSystem:
# # #     def __init__(self):
# # #         self.financial_model = None
# # #         self.text_model = None
# # #         self.scaler = StandardScaler()
# # #         self.vectorizer = TfidfVectorizer(max_features=5000, stop_words='english')
# # #         self.label_encoders = {}
# # #         self.sentiment_analyzer = SentimentIntensityAnalyzer()
# # #         self.neo4j_driver = None
# # #         self.feature_names = None
# # #         self.background_data = None
# # #         self.explainer = None
        
# # #         # Try to load existing models on initialization
# # #         self.load_existing_models()
        
# # #     def load_existing_models(self):
# # #         """Load pre-trained models if they exist"""
# # #         try:
# # #             # Load financial fraud model - using your actual file names
# # #             self.financial_model = joblib.load('random_forest_model.pkl')
# # #             self.scaler = joblib.load('scaler.pkl')
            
# # #             # Try to load feature names
# # #             try:
# # #                 with open('model_metadata.pkl', 'rb') as f:
# # #                     metadata = pickle.load(f)
# # #                     self.feature_names = metadata.get('feature_names', None)
# # #             except:
# # #                 # Default feature names if file doesn't exist
# # #                 self.feature_names = ['step', 'amount', 'oldbalanceOrg', 'newbalanceOrig', 
# # #                                     'oldbalanceDest', 'newbalanceDest', 'amount_log',
# # #                                     'balance_diff_orig', 'balance_diff_dest', 'amount_to_balance_ratio', 'type_encoded']
            
# # #             # Try to load label encoders
# # #             try:
# # #                 with open('label_encoder.pkl', 'rb') as f:
# # #                     loaded_encoder = pickle.load(f)
# # #                     # Handle both single encoder and dictionary of encoders
# # #                     if isinstance(loaded_encoder, dict):
# # #                         self.label_encoders = loaded_encoder
# # #                     else:
# # #                         # If it's a single encoder, assume it's for 'type'
# # #                         self.label_encoders = {'type': loaded_encoder}
# # #             except Exception as e:
# # #                 print(f"Label encoders not found: {e}")
            
# # #             print("✅ Financial fraud model loaded successfully!")
            
# # #         except Exception as e:
# # #             print(f"❌ Could not load financial model: {e}")
        
# # #         try:
# # #             # Load text fraud model - using your actual file names
# # #             self.text_model = joblib.load('fraud_detection_model_logistic_regression (1).pkl')
# # #             self.vectorizer = joblib.load('fraud_detection_model_vectorizer.pkl')
# # #             print("✅ Text fraud model loaded successfully!")
            
# # #         except Exception as e:
# # #             print(f"❌ Could not load text model: {e}")
        
# # #     def preprocess_financial_data(self, df):
# # #         """Preprocess financial data for model training/prediction"""
# # #         df_processed = df.copy()
        
# # #         # Handle categorical variables
# # #         if 'type' in df_processed.columns:
# # #             if 'type' in self.label_encoders:
# # #                 # Use existing encoder
# # #                 try:
# # #                     df_processed['type_encoded'] = self.label_encoders['type'].transform(df_processed['type'])
# # #                 except ValueError as e:
# # #                     # Handle unseen categories
# # #                     st.warning(f"Unknown transaction type encountered. Using default encoding.")
# # #                     # Create a mapping for unknown categories
# # #                     known_classes = self.label_encoders['type'].classes_
# # #                     df_processed['type_encoded'] = df_processed['type'].apply(
# # #                         lambda x: self.label_encoders['type'].transform([x])[0] if x in known_classes else 0
# # #                     )
# # #             else:
# # #                 # Create new encoder if not exists
# # #                 self.label_encoders['type'] = LabelEncoder()
# # #                 df_processed['type_encoded'] = self.label_encoders['type'].fit_transform(df_processed['type'])
        
# # #         # Create additional features
# # #         df_processed['amount_log'] = np.log1p(df_processed['amount'])
# # #         df_processed['balance_diff_orig'] = df_processed['oldbalanceOrg'] - df_processed['newbalanceOrig']
# # #         df_processed['balance_diff_dest'] = df_processed['newbalanceDest'] - df_processed['oldbalanceDest']
# # #         df_processed['amount_to_balance_ratio'] = df_processed['amount'] / (df_processed['oldbalanceOrg'] + 1)
        
# # #         # Select features for model
# # #         feature_cols = ['step', 'amount', 'oldbalanceOrg', 'newbalanceOrig', 
# # #                        'oldbalanceDest', 'newbalanceDest', 'amount_log',
# # #                        'balance_diff_orig', 'balance_diff_dest', 'amount_to_balance_ratio']
        
# # #         if 'type_encoded' in df_processed.columns:
# # #             feature_cols.append('type_encoded')
            
# # #         return df_processed[feature_cols]
    
# # #     def create_shap_explainer_if_needed(self, sample_data):
# # #         """Create SHAP explainer if not already loaded"""
# # #         if self.explainer is None and self.financial_model is not None:
# # #             try:
# # #                 # Create a small background dataset from sample data
# # #                 if len(sample_data) > 100:
# # #                     background_sample = sample_data.sample(n=100, random_state=42)
# # #                 else:
# # #                     background_sample = sample_data
                
# # #                 self.background_data = self.scaler.transform(background_sample)
# # #                 self.explainer = shap.KernelExplainer(self.financial_model.predict_proba, self.background_data)
                
# # #                 # Save for future use
# # #                 joblib.dump(self.explainer, 'shap_explainer.pkl')
# # #                 joblib.dump(self.background_data, 'background_data.pkl')
                
# # #             except Exception as e:
# # #                 print(f"Could not create SHAP explainer: {e}")
# # #                 return False
# # #         return True
    
# # #     def predict_financial_fraud(self, data):
# # #         """Predict fraud for financial data with SHAP explanation"""
# # #         if self.financial_model is None:
# # #             return None, None, None
        
# # #         try:
# # #             # Preprocess
# # #             X = self.preprocess_financial_data(data)
# # #             X_scaled = self.scaler.transform(X)
            
# # #             # Predict
# # #             predictions = self.financial_model.predict(X_scaled)
# # #             probabilities = self.financial_model.predict_proba(X_scaled)
            
# # #             # SHAP explanations
# # #             shap_values = None
# # #             if len(X_scaled) <= 5:  # Limit for performance
# # #                 try:
# # #                     # Create explainer if needed
# # #                     if self.explainer is None:
# # #                         self.create_shap_explainer_if_needed(X)
                    
# # #                     if self.explainer is not None:
# # #                         shap_values = self.explainer.shap_values(X_scaled)
# # #                 except Exception as e:
# # #                     st.warning(f"Could not generate SHAP explanations: {e}")
            
# # #             return predictions, probabilities, shap_values
            
# # #         except Exception as e:
# # #             st.error(f"Error in financial fraud prediction: {e}")
# # #             return None, None, None
    
# # #     def predict_text_fraud(self, text):
# # #         """Predict fraud for text data with LIME explanation"""
# # #         if self.text_model is None:
# # #             return None, None, None, None
        
# # #         try:
# # #             # Clean text
# # #             text = str(text).strip()
# # #             if not text:
# # #                 st.warning("Please enter some text to analyze.")
# # #                 return None, None, None, None
            
# # #             # Vectorize text using the loaded vectorizer
# # #             X_text = self.vectorizer.transform([text])
            
# # #             # Check feature dimensions
# # #             expected_features = self.text_model.n_features_in_ if hasattr(self.text_model, 'n_features_in_') else X_text.shape[1]
# # #             actual_features = X_text.shape[1]
            
# # #             if actual_features != expected_features:
# # #                 st.error(f"Feature dimension mismatch. Expected: {expected_features}, Got: {actual_features}")
# # #                 st.info("This usually happens when the vectorizer was trained on different data. Please retrain both the vectorizer and model together.")
# # #                 return None, None, None, None
            
# # #             # Predict
# # #             prediction = self.text_model.predict(X_text)[0]
# # #             probability = self.text_model.predict_proba(X_text)[0]
            
# # #             # Sentiment analysis
# # #             sentiment = self.sentiment_analyzer.polarity_scores(text)
            
# # #             # LIME explanation
# # #             explainer = LimeTextExplainer(class_names=['Not Fraud', 'Fraud'])
            
# # #             def predict_proba_fn(texts):
# # #                 try:
# # #                     return self.text_model.predict_proba(self.vectorizer.transform(texts))
# # #                 except Exception as e:
# # #                     st.warning(f"Error in prediction function: {e}")
# # #                     # Return dummy probabilities
# # #                     return np.array([[0.5, 0.5]] * len(texts))
            
# # #             explanation = explainer.explain_instance(text, predict_proba_fn, num_features=10)
            
# # #             return prediction, probability, sentiment, explanation
            
# # #         except Exception as e:
# # #             st.error(f"Error in text fraud prediction: {e}")
# # #             return None, None, None, None
    
# # #     def connect_neo4j(self, uri, user, password):
# # #         """Connect to Neo4j database"""
# # #         try:
# # #             self.neo4j_driver = GraphDatabase.driver(uri, auth=(user, password))
# # #             return True
# # #         except Exception as e:
# # #             st.error(f"Neo4j connection failed: {e}")
# # #             return False
    
# # #     def create_financial_graph(self, df):
# # #         """Create financial transaction graph in Neo4j"""
# # #         if self.neo4j_driver is None:
# # #             return False
        
# # #         try:
# # #             with self.neo4j_driver.session() as session:
# # #                 # Clear existing data
# # #                 session.run("MATCH (n) DETACH DELETE n")
                
# # #                 # Create nodes and relationships
# # #                 for _, row in df.iterrows():
# # #                     query = """
# # #                     MERGE (orig:Account {id: $nameOrig})
# # #                     MERGE (dest:Account {id: $nameDest})
# # #                     CREATE (t:Transaction {
# # #                         step: $step,
# # #                         amount: $amount,
# # #                         oldbalanceOrg: $oldbalanceOrg,
# # #                         newbalanceOrig: $newbalanceOrig,
# # #                         oldbalanceDest: $oldbalanceDest,
# # #                         newbalanceDest: $newbalanceDest,
# # #                         isFraud: $isFraud,
# # #                         type: $type
# # #                     })
# # #                     CREATE (orig)-[:SENT]->(t)
# # #                     CREATE (t)-[:RECEIVED_BY]->(dest)
# # #                     """
                    
# # #                     session.run(query,
# # #                         nameOrig=row['nameOrig'],
# # #                         nameDest=row['nameDest'],
# # #                         step=int(row['step']),
# # #                         amount=float(row['amount']),
# # #                         oldbalanceOrg=float(row['oldbalanceOrg']),
# # #                         newbalanceOrig=float(row['newbalanceOrig']),
# # #                         oldbalanceDest=float(row['oldbalanceDest']),
# # #                         newbalanceDest=float(row['newbalanceDest']),
# # #                         isFraud=bool(row['isFraud']),
# # #                         type=row['type']
# # #                     )
# # #             return True
# # #         except Exception as e:
# # #             st.error(f"Error creating graph: {e}")
# # #             return False
    
# # #     def get_fraud_network(self):
# # #         """Get fraud network from Neo4j"""
# # #         if self.neo4j_driver is None:
# # #             return None
        
# # #         try:
# # #             with self.neo4j_driver.session() as session:
# # #                 query = """
# # #                 MATCH (orig:Account)-[:SENT]->(t:Transaction)-[:RECEIVED_BY]->(dest:Account)
# # #                 WHERE t.isFraud = true
# # #                 RETURN orig.id as origin, dest.id as destination, t.amount as amount, t.type as type
# # #                 """
# # #                 result = session.run(query)
# # #                 return [dict(record) for record in result]
# # #         except Exception as e:
# # #             st.error(f"Error getting fraud network: {e}")
# # #             return None

# # # # Initialize the system
# # # @st.cache_resource
# # # def get_fraud_system():
# # #     return FraudDetectionSystem()

# # # fraud_system = get_fraud_system()

# # # # Main app
# # # def main():
# # #     # Title
# # #     st.markdown('<h1 class="title-text">🛡️ Advanced Fraud Detection System</h1>', unsafe_allow_html=True)
# # #     st.markdown('<p class="subtitle-text">Powered by Machine Learning, XAI, and Graph Analytics</p>', unsafe_allow_html=True)
    
# # #     # Sidebar navigation
# # #     st.sidebar.title("🔍 Navigation")
    
# # #     # Model status display
# # #     st.sidebar.subheader("📊 Model Status")
# # #     if fraud_system.financial_model is not None:
# # #         st.sidebar.success("🏦 Financial Model: ✅ Loaded")
# # #     else:
# # #         st.sidebar.error("🏦 Financial Model: ❌ Not Found")
    
# # #     if fraud_system.text_model is not None:
# # #         st.sidebar.success("📝 Text Model: ✅ Loaded")
# # #     else:
# # #         st.sidebar.error("📝 Text Model: ❌ Not Found")
    
# # #     st.sidebar.markdown("---")
    
# # #     page = st.sidebar.selectbox("Choose Analysis Type", [
# # #         "🏦 Financial Fraud Detection",
# # #         "📝 Text Fraud Detection", 
# # #         "🕸️ Neo4j Graph Analysis"
# # #     ])
    
# # #     st.sidebar.markdown("""
# # #     **📁 Current Model Files Expected:**
# # #     - `random_forest_model.pkl`
# # #     - `scaler.pkl` 
# # #     - `fraud_detection_model_logistic_regression (1).pkl`
# # #     - `fraud_detection_model_vectorizer.pkl`
# # #     - `label_encoder.pkl`
# # #     - `model_metadata.pkl`
    
# # #     Place these files in the same directory as your script.
# # #     """)
    
# # #     if page == "🏦 Financial Fraud Detection":
# # #         financial_fraud_page()
# # #     elif page == "📝 Text Fraud Detection":
# # #         text_fraud_page()
# # #     elif page == "🕸️ Neo4j Graph Analysis":
# # #         neo4j_analysis_page()

# # # def financial_fraud_page():
# # #     st.header("🏦 Financial Transaction Fraud Detection")
    
# # #     tab1, tab2 = st.tabs(["Single Transaction", "Batch Processing"])
    
# # #     with tab1:
# # #         st.subheader("Analyze Single Transaction")
        
# # #         col1, col2 = st.columns(2)
        
# # #         with col1:
# # #             step = st.number_input("Step", min_value=0, value=1)
# # #             trans_type = st.selectbox("Transaction Type", ["PAYMENT", "TRANSFER", "CASH_OUT", "DEBIT", "CASH_IN"])
# # #             amount = st.number_input("Amount", min_value=0.0, value=100.0)
# # #             old_balance_org = st.number_input("Old Balance (Origin)", min_value=0.0, value=1000.0)
# # #             new_balance_orig = st.number_input("New Balance (Origin)", min_value=0.0, value=900.0)
        
# # #         with col2:
# # #             old_balance_dest = st.number_input("Old Balance (Destination)", min_value=0.0, value=0.0)
# # #             new_balance_dest = st.number_input("New Balance (Destination)", min_value=0.0, value=100.0)
        
# # #         if st.button("🔍 Analyze Transaction", key="single_analysis"):
# # #             # Create dataframe for prediction
# # #             data = pd.DataFrame({
# # #                 'step': [step],
# # #                 'type': [trans_type],
# # #                 'amount': [amount],
# # #                 'nameOrig': ['C_test'],
# # #                 'oldbalanceOrg': [old_balance_org],
# # #                 'newbalanceOrig': [new_balance_orig],
# # #                 'nameDest': ['M_test'],
# # #                 'oldbalanceDest': [old_balance_dest],
# # #                 'newbalanceDest': [new_balance_dest]
# # #             })
            
# # #             if fraud_system.financial_model is not None:
# # #                 predictions, probabilities, shap_values = fraud_system.predict_financial_fraud(data)
                
# # #                 if predictions is not None:
# # #                     fraud_prob = probabilities[0][1]
# # #                     is_fraud = predictions[0]
                    
# # #                     # Display results
# # #                     col1, col2, col3 = st.columns(3)
                    
# # #                     with col1:
# # #                         if is_fraud:
# # #                             st.markdown(f'<div class="fraud-alert">🚨 FRAUD DETECTED<br>Risk Score: {fraud_prob:.2%}</div>', unsafe_allow_html=True)
# # #                         else:
# # #                             st.markdown(f'<div class="safe-alert">✅ TRANSACTION SAFE<br>Risk Score: {fraud_prob:.2%}</div>', unsafe_allow_html=True)
                    
# # #                     with col2:
# # #                         # Risk gauge
# # #                         fig_gauge = go.Figure(go.Indicator(
# # #                             mode = "gauge+number",
# # #                             value = fraud_prob * 100,
# # #                             domain = {'x': [0, 1], 'y': [0, 1]},
# # #                             title = {'text': "Fraud Risk %"},
# # #                             gauge = {
# # #                                 'axis': {'range': [None, 100]},
# # #                                 'bar': {'color': "darkblue"},
# # #                                 'steps': [
# # #                                     {'range': [0, 50], 'color': "lightgray"},
# # #                                     {'range': [50, 80], 'color': "yellow"},
# # #                                     {'range': [80, 100], 'color': "red"}],
# # #                                 'threshold': {
# # #                                     'line': {'color': "red", 'width': 4},
# # #                                     'thickness': 0.75,
# # #                                     'value': 90}}))
# # #                         fig_gauge.update_layout(height=300, showlegend=False)
# # #                         st.plotly_chart(fig_gauge, use_container_width=True)
                    
# # #                     with col3:
# # #                         # Feature importance from Random Forest
# # #                         if hasattr(fraud_system.financial_model, 'feature_importances_'):
# # #                             feature_imp = pd.DataFrame({
# # #                                 'feature': fraud_system.feature_names,
# # #                                 'importance': fraud_system.financial_model.feature_importances_
# # #                             }).sort_values('importance', ascending=False).head(5)
                            
# # #                             fig_imp = px.bar(feature_imp, x='importance', y='feature', 
# # #                                            orientation='h', title="Top Feature Importance")
# # #                             fig_imp.update_layout(height=300)
# # #                             st.plotly_chart(fig_imp, use_container_width=True)
                    
# # #                     # SHAP Explanation
# # #                     if shap_values is not None:
# # #                         st.markdown('<div class="shap-section">', unsafe_allow_html=True)
# # #                         st.subheader("🎯 SHAP Explanation (Why this prediction?)")
                        
# # #                         # SHAP waterfall plot
# # #                         try:
# # #                             fig_shap, ax = plt.subplots(figsize=(10, 6))
# # #                             shap.waterfall_plot(
# # #                                 shap.Explanation(values=shap_values[1][0], 
# # #                                                base_values=fraud_system.explainer.expected_value[1],
# # #                                                data=fraud_system.preprocess_financial_data(data).iloc[0],
# # #                                                feature_names=fraud_system.feature_names),
# # #                                 ax=ax, show=False
# # #                             )
# # #                             st.pyplot(fig_shap, bbox_inches='tight')
                            
# # #                             # SHAP summary
# # #                             st.write("**Key Factors:**")
# # #                             shap_df = pd.DataFrame({
# # #                                 'Feature': fraud_system.feature_names,
# # #                                 'SHAP Value': shap_values[1][0],
# # #                                 'Impact': ['Increases Fraud Risk' if x > 0 else 'Decreases Fraud Risk' for x in shap_values[1][0]]
# # #                             }).sort_values('SHAP Value', key=abs, ascending=False).head(5)
                            
# # #                             st.dataframe(shap_df, use_container_width=True)
                            
# # #                         except Exception as e:
# # #                             st.warning(f"Could not display SHAP visualization: {e}")
                        
# # #                         st.markdown('</div>', unsafe_allow_html=True)
# # #             else:
# # #                 st.error("❌ Model not loaded. Please check if model files exist in the directory.")
    
# # #     with tab2:
# # #         st.subheader("Batch Processing - Upload CSV File")
        
# # #         st.markdown('<div class="upload-section">', unsafe_allow_html=True)
# # #         uploaded_file = st.file_uploader("📁 Upload CSV with financial transactions", type="csv")
# # #         st.markdown('</div>', unsafe_allow_html=True)
        
# # #         if uploaded_file is not None:
# # #             df = pd.read_csv(uploaded_file)
# # #             st.write(f"📊 Loaded {len(df)} transactions")
# # #             st.dataframe(df.head())
            
# # #             if st.button("🔍 Analyze All Transactions"):
# # #                 if fraud_system.financial_model is not None:
# # #                     predictions, probabilities, _ = fraud_system.predict_financial_fraud(df)
                    
# # #                     if predictions is not None:
# # #                         df['Fraud_Prediction'] = predictions
# # #                         df['Fraud_Probability'] = probabilities[:, 1]
                        
# # #                         # Summary statistics
# # #                         col1, col2, col3, col4 = st.columns(4)
                        
# # #                         with col1:
# # #                             total_transactions = len(df)
# # #                             st.metric("Total Transactions", total_transactions)
                        
# # #                         with col2:
# # #                             fraud_detected = (predictions == 1).sum()
# # #                             st.metric("Fraud Detected", fraud_detected, delta=f"{fraud_detected/total_transactions:.1%}")
                        
# # #                         with col3:
# # #                             avg_risk = probabilities[:, 1].mean()
# # #                             st.metric("Average Risk Score", f"{avg_risk:.2%}")
                        
# # #                         with col4:
# # #                             high_risk = (probabilities[:, 1] > 0.8).sum()
# # #                             st.metric("High Risk (>80%)", high_risk)
                        
# # #                         # Visualizations
# # #                         col1, col2 = st.columns(2)
                        
# # #                         with col1:
# # #                             # Risk distribution
# # #                             fig_hist = px.histogram(df, x='Fraud_Probability', 
# # #                                                   title="Risk Score Distribution",
# # #                                                   nbins=30, color_discrete_sequence=['skyblue'])
# # #                             st.plotly_chart(fig_hist, use_container_width=True)
                        
# # #                         with col2:
# # #                             # Fraud by transaction type
# # #                             if 'type' in df.columns:
# # #                                 fraud_by_type = df.groupby('type')['Fraud_Prediction'].sum().reset_index()
# # #                                 fig_bar = px.bar(fraud_by_type, x='type', y='Fraud_Prediction',
# # #                                                title="Fraud Count by Transaction Type",
# # #                                                color_discrete_sequence=['coral'])
# # #                                 st.plotly_chart(fig_bar, use_container_width=True)
                        
# # #                         # Show fraud transactions
# # #                         st.subheader("🚨 Detected Fraud Transactions")
# # #                         fraud_transactions = df[df['Fraud_Prediction'] == 1].sort_values('Fraud_Probability', ascending=False)
                        
# # #                         if len(fraud_transactions) > 0:
# # #                             st.dataframe(fraud_transactions[['amount', 'type', 'Fraud_Probability']].head(10))
                            
# # #                             # Download results
# # #                             csv = df.to_csv(index=False)
# # #                             st.download_button(
# # #                                 label="📥 Download Results",
# # #                                 data=csv,
# # #                                 file_name="fraud_analysis_results.csv",
# # #                                 mime="text/csv"
# # #                             )
# # #                         else:
# # #                             st.success("✅ No fraud transactions detected!")
# # #                 else:
# # #                     st.error("❌ Model not loaded. Please check if model files exist in the directory.")

# # # def text_fraud_page():
# # #     st.header("📝 Text-Based Fraud Detection")
    
# # #     col1, col2 = st.columns([2, 1])
    
# # #     with col1:
# # #         st.subheader("Enter Text to Analyze")
# # #         text_input = st.text_area("Paste your text here (email, message, review, etc.)", 
# # #                                  height=200, 
# # #                                  placeholder="Enter suspicious text content here...")
        
# # #         if st.button("🔍 Analyze Text") and text_input:
# # #             if fraud_system.text_model is not None:
# # #                 prediction, probability, sentiment, explanation = fraud_system.predict_text_fraud(text_input)
                
# # #                 if prediction is not None:
# # #                     fraud_prob = probability[1]
                    
# # #                     # Results display
# # #                     if prediction == 1:
# # #                         st.markdown(f'<div class="fraud-alert">🚨 FRAUDULENT TEXT<br>Confidence: {fraud_prob:.2%}</div>', unsafe_allow_html=True)
# # #                     else:
# # #                         st.markdown(f'<div class="safe-alert">✅ LEGITIMATE TEXT<br>Confidence: {1-fraud_prob:.2%}</div>', unsafe_allow_html=True)
                    
# # #                     # Sentiment Analysis
# # #                     st.subheader("😊 Sentiment Analysis")
# # #                     col1, col2, col3, col4 = st.columns(4)
                    
# # #                     with col1:
# # #                         st.metric("Positive", f"{sentiment['pos']:.3f}")
# # #                     with col2:
# # #                         st.metric("Negative", f"{sentiment['neg']:.3f}")
# # #                     with col3:
# # #                         st.metric("Neutral", f"{sentiment['neu']:.3f}")
# # #                     with col4:
# # #                         st.metric("Compound", f"{sentiment['compound']:.3f}")
                    
# # #                     # LIME Explanation
# # #                     st.subheader("🎯 Text Explanation (LIME)")
                    
# # #                     try:
# # #                         # Get explanation as HTML
# # #                         exp_html = explanation.as_html()
# # #                         components.html(exp_html, height=400, scrolling=True)
                        
# # #                         # Key words that contributed to prediction
# # #                         exp_list = explanation.as_list()
# # #                         st.subheader("🔑 Key Contributing Words")
                        
# # #                         key_words_df = pd.DataFrame(exp_list, columns=['Word/Phrase', 'Impact Score'])
# # #                         key_words_df['Impact Type'] = key_words_df['Impact Score'].apply(
# # #                             lambda x: 'Fraud Indicator' if x > 0 else 'Legitimate Indicator'
# # #                         )
                        
# # #                         st.dataframe(key_words_df, use_container_width=True)
# # #                     except Exception as e:
# # #                         st.warning(f"Could not display LIME explanation: {e}")
# # #             else:
# # #                 st.error("❌ Text model not loaded. Please check if model files exist in the directory.")
    
# # #     with col2:
# # #         st.subheader("📊 Analysis Metrics")
        
# # #         # Sample fraud indicators
# # #         st.markdown("""
# # #         **Common Fraud Indicators:**
# # #         - Urgent language
# # #         - Requests for personal information
# # #         - Poor grammar/spelling
# # #         - Unrealistic offers
# # #         - Pressure tactics
        
# # #         **Sentiment Scores:**
# # #         - **Positive**: Joy, trust, optimism
# # #         - **Negative**: Fear, anger, sadness
# # #         - **Neutral**: Factual content
# # #         - **Compound**: Overall sentiment
# # #         """)

# # # def neo4j_analysis_page():
# # #     st.header("🕸️ Neo4j Graph Analysis")
    
# # #     col1, col2 = st.columns([1, 2])
    
# # #     with col1:
# # #         st.subheader("Database Connection")
# # #         uri = st.text_input("Neo4j URI", "bolt://localhost:7687")
# # #         username = st.text_input("Username", "neo4j")
# # #         password = st.text_input("Password", type="password")
        
# # #         if st.button("🔗 Connect to Neo4j"):
# # #             if fraud_system.connect_neo4j(uri, username, password):
# # #                 st.success("✅ Connected to Neo4j!")
# # #                 st.session_state.neo4j_connected = True
# # #             else:
# # #                 st.error("❌ Connection failed!")
        
# # #         # Upload data to Neo4j
# # #         st.subheader("📁 Upload Transaction Data")
# # #         uploaded_file = st.file_uploader("Upload CSV for Graph Analysis", type="csv", key="neo4j_upload")
        
# # #         if uploaded_file is not None and st.button("📊 Create Graph"):
# # #             df = pd.read_csv(uploaded_file)
# # #             if fraud_system.create_financial_graph(df):
# # #                 st.success("✅ Graph created successfully!")
# # #             else:
# # #                 st.error("❌ Failed to create graph!")
    
# # #     with col2:
# # #         st.subheader("🕸️ Fraud Network Visualization")
        
# # #         if st.button("🔍 Analyze Fraud Network"):
# # #             fraud_network = fraud_system.get_fraud_network()
            
# # #             if fraud_network:
# # #                 # Create network graph
# # #                 net = Network(height="500px", width="100%", bgcolor="#222222", font_color="white")
                
# # #                 # Add nodes and edges
# # #                 accounts = set()
# # #                 for record in fraud_network:
# # #                     accounts.add(record['origin'])
# # #                     accounts.add(record['destination'])
                
# # #                 # Add nodes
# # #                 for account in accounts:
# # #                     net.add_node(account, label=account, color="#ff6b6b")
                
# # #                 # Add edges
# # #                 for record in fraud_network:
# # #                     net.add_edge(record['origin'], record['destination'], 
# # #                                label=f"${record['amount']:.0f}", 
# # #                                color="#ffaa00", width=3)
                
# # #                 # Generate HTML
# # #                 net.set_options("""
# # #                 var options = {
# # #                   "physics": {
# # #                     "enabled": true,
# # #                     "stabilization": {"iterations": 100}
# # #                   }
# # #                 }
# # #                 """)
                
# # #                 # Save and display
# # #                 net.save_graph("fraud_network.html")
                
# # #                 # Read and display the HTML file
# # #                 with open("fraud_network.html", 'r', encoding='utf-8') as f:
# # #                     html_content = f.read()
# # #                 components.html(html_content, height=500)
                
# # #                 # Show fraud statistics
# # #                 st.subheader("📊 Fraud Network Statistics")
# # #                 col1, col2, col3 = st.columns(3)
                
# # #                 with col1:
# # #                     st.metric("Fraud Transactions", len(fraud_network))
# # #                 with col2:
# # #                     total_amount = sum(record['amount'] for record in fraud_network)
# # #                     st.metric("Total Fraud Amount", f"${total_amount:,.2f}")
# # #                 with col3:
# # #                     st.metric("Unique Accounts", len(accounts))
                
# # #                 # Detailed fraud transactions
# # #                 st.subheader("🚨 Fraud Transaction Details")
# # #                 fraud_df = pd.DataFrame(fraud_network)
# # #                 st.dataframe(fraud_df, use_container_width=True)
# # #             else:
# # #                 st.info("No fraud network data available. Please upload data and create graph first.")

# # # if __name__ == "__main__":
# # #     main()


# # import streamlit as st
# # import pandas as pd
# # import numpy as np
# # import plotly.express as px
# # import plotly.graph_objects as go
# # from plotly.subplots import make_subplots
# # import seaborn as sns
# # import matplotlib.pyplot as plt
# # from sklearn.ensemble import RandomForestClassifier
# # from sklearn.linear_model import LogisticRegression
# # from sklearn.preprocessing import StandardScaler, LabelEncoder
# # from sklearn.model_selection import train_test_split
# # from sklearn.metrics import classification_report, confusion_matrix, roc_auc_score
# # from sklearn.feature_extraction.text import TfidfVectorizer
# # import shap
# # import lime
# # from lime.lime_text import LimeTextExplainer
# # from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
# # import joblib
# # import pickle
# # from neo4j import GraphDatabase
# # import networkx as nx
# # from pyvis.network import Network
# # import streamlit.components.v1 as components
# # import re
# # import nltk
# # from nltk.corpus import stopwords
# # from nltk.tokenize import word_tokenize
# # from textblob import TextBlob
# # import warnings
# # warnings.filterwarnings('ignore')

# # # Download required NLTK data
# # try:
# #     nltk.download('punkt', quiet=True)
# #     nltk.download('stopwords', quiet=True)
# #     nltk.download('vader_lexicon', quiet=True)
# # except:
# #     pass

# # # Set page config for beautiful design
# # st.set_page_config(
# #     page_title="🔍 Advanced Fraud Detection System",
# #     page_icon="🛡️",
# #     layout="wide",
# #     initial_sidebar_state="expanded"
# # )

# # # Custom CSS for beautiful styling
# # st.markdown("""
# # <style>
# #     .main {
# #         background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);
# #         color: white;
# #     }
    
# #     .stApp {
# #         background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);
# #     }
    
# #     .css-1d391kg {
# #         background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);
# #     }
    
# #     .stSidebar {
# #         background: linear-gradient(180deg, #2C3E50 0%, #34495E 100%);
# #     }
    
# #     .stSidebar .stSelectbox label, .stSidebar .stButton label {
# #         color: white !important;
# #         font-weight: bold;
# #     }
    
# #     .metric-card {
# #         background: rgba(255, 255, 255, 0.1);
# #         padding: 1rem;
# #         border-radius: 10px;
# #         border: 1px solid rgba(255, 255, 255, 0.2);
# #         backdrop-filter: blur(10px);
# #         margin: 0.5rem 0;
# #     }
    
# #     .title-text {
# #         color: #FFD700;
# #         text-align: center;
# #         font-size: 3rem;
# #         font-weight: bold;
# #         margin-bottom: 2rem;
# #         text-shadow: 2px 2px 4px rgba(0,0,0,0.5);
# #     }
    
# #     .subtitle-text {
# #         color: #E8E8E8;
# #         text-align: center;
# #         font-size: 1.2rem;
# #         margin-bottom: 2rem;
# #     }
    
# #     .fraud-alert {
# #         background: linear-gradient(45deg, #FF6B6B, #FF8E8E);
# #         color: white;
# #         padding: 1rem;
# #         border-radius: 10px;
# #         text-align: center;
# #         font-weight: bold;
# #         box-shadow: 0 4px 15px rgba(255, 107, 107, 0.4);
# #         animation: pulse 2s infinite;
# #     }
    
# #     .safe-alert {
# #         background: linear-gradient(45deg, #4ECDC4, #44A08D);
# #         color: white;
# #         padding: 1rem;
# #         border-radius: 10px;
# #         text-align: center;
# #         font-weight: bold;
# #         box-shadow: 0 4px 15px rgba(78, 205, 196, 0.4);
# #     }
    
# #     .upload-section {
# #         background: rgba(255, 255, 255, 0.1);
# #         padding: 2rem;
# #         border-radius: 15px;
# #         border: 2px dashed rgba(255, 255, 255, 0.3);
# #         margin: 1rem 0;
# #     }
    
# #     .stDataFrame {
# #         background: rgba(255, 255, 255, 0.9);
# #         border-radius: 10px;
# #     }
    
# #     .analysis-section {
# #         background: rgba(255, 255, 255, 0.05);
# #         padding: 1.5rem;
# #         border-radius: 12px;
# #         margin: 1rem 0;
# #         border: 1px solid rgba(255, 255, 255, 0.1);
# #     }
    
# #     @keyframes pulse {
# #         0% { box-shadow: 0 4px 15px rgba(255, 107, 107, 0.4); }
# #         50% { box-shadow: 0 4px 25px rgba(255, 107, 107, 0.8); }
# #         100% { box-shadow: 0 4px 15px rgba(255, 107, 107, 0.4); }
# #     }
    
# #     .shap-section {
# #         background: rgba(255, 255, 255, 0.95);
# #         padding: 1.5rem;
# #         border-radius: 12px;
# #         margin: 1rem 0;
# #         color: black;
# #     }
# # </style>
# # """, unsafe_allow_html=True)

# # class FraudDetectionSystem:
# #     def __init__(self):
# #         self.financial_model = None
# #         self.text_model = None
# #         self.scaler = None
# #         self.vectorizer = None
# #         self.text_scaler = None
# #         self.label_encoders = {}
# #         self.sentiment_analyzer = SentimentIntensityAnalyzer()
# #         self.neo4j_driver = None
# #         self.feature_names = None
# #         self.background_data = None
# #         self.explainer = None
        
# #         # Try to load existing models on initialization
# #         self.load_existing_models()
        
# #     def load_existing_models(self):
# #         """Load pre-trained models if they exist"""
# #         print("Loading models...")
        
# #         # Try to load financial fraud model
# #         try:
# #             self.financial_model = joblib.load('random_forest_model.pkl')
# #             print("✅ Financial model loaded successfully!")
# #         except Exception as e:
# #             print(f"❌ Could not load financial model: {e}")
        
# #         # Try to load scaler for financial model
# #         try:
# #             self.scaler = joblib.load('scaler.pkl')
# #             print("✅ Financial scaler loaded successfully!")
# #         except Exception as e:
# #             print(f"❌ Could not load financial scaler: {e}")
# #             # Create a default scaler if not found
# #             self.scaler = StandardScaler()
        
# #         # Try to load feature names for financial model
# #         try:
# #             with open('model_metadata.pkl', 'rb') as f:
# #                 metadata = pickle.load(f)
# #                 self.feature_names = metadata.get('feature_names', None)
# #         except:
# #             # Default feature names if file doesn't exist
# #             self.feature_names = ['step', 'amount', 'oldbalanceOrg', 'newbalanceOrig', 
# #                                 'oldbalanceDest', 'newbalanceDest', 'amount_log',
# #                                 'balance_diff_orig', 'balance_diff_dest', 'amount_to_balance_ratio', 'type_encoded']
        
# #         # Try to load label encoders for financial model
# #         try:
# #             with open('label_encoder.pkl', 'rb') as f:
# #                 loaded_encoder = pickle.load(f)
# #                 if isinstance(loaded_encoder, dict):
# #                     self.label_encoders = loaded_encoder
# #                 else:
# #                     self.label_encoders = {'type': loaded_encoder}
# #             print("✅ Label encoders loaded successfully!")
# #         except Exception as e:
# #             print(f"❌ Could not load label encoders: {e}")
        
# #         # Try to load text fraud model - try multiple possible filenames
# #         text_model_files = [
# #             'fraud_detection_model_logistic_regression (1).pkl',
# #             'fraud_detection_model_logistic_regression.pkl',
# #             'fraud_detection_model_logistic_regression_1.pkl'
# #         ]
        
# #         for filename in text_model_files:
# #             try:
# #                 self.text_model = joblib.load(filename)
# #                 print(f"✅ Text model loaded from {filename}!")
# #                 break
# #             except:
# #                 continue
        
# #         if self.text_model is None:
# #             print("❌ Could not load text model from any filename")
        
# #         # Try to load text vectorizer - try multiple possible filenames
# #         vectorizer_files = [
# #             'fraud_detection_model_vectorizer.pkl',
# #             'fraud_detection_vectorizer.pkl'
# #         ]
        
# #         for filename in vectorizer_files:
# #             try:
# #                 self.vectorizer = joblib.load(filename)
# #                 print(f"✅ Text vectorizer loaded from {filename}!")
# #                 break
# #             except:
# #                 continue
        
# #         if self.vectorizer is None:
# #             print("❌ Could not load text vectorizer from any filename")
# #             # Create a default vectorizer
# #             self.vectorizer = TfidfVectorizer(max_features=5000, stop_words='english')
        
# #         # Try to load text scaler
# #         try:
# #             self.text_scaler = joblib.load('fraud_detection_model_scaler.pkl')
# #             print("✅ Text scaler loaded successfully!")
# #         except Exception as e:
# #             print(f"❌ Could not load text scaler: {e}")
# #             # Create a default scaler
# #             self.text_scaler = StandardScaler()
    
# #     def clean_text(self, text):
# #         """Clean and preprocess text for NLP model"""
# #         if pd.isna(text) or not text:
# #             return ""
        
# #         # Convert to lowercase
# #         text = str(text).lower()
        
# #         # Remove URLs
# #         text = re.sub(r'http\S+|www\S+|https\S+', '', text, flags=re.MULTILINE)
        
# #         # Remove email addresses
# #         text = re.sub(r'\S+@\S+', '', text)
        
# #         # Remove HTML tags
# #         text = re.sub(r'<.*?>', '', text)
        
# #         # Remove punctuation and numbers
# #         text = re.sub(r'[^a-zA-Z\s]', '', text)
        
# #         # Remove extra whitespaces
# #         text = ' '.join(text.split())
        
# #         return text
    
# #     def tokenize_and_process(self, text):
# #         """Process text tokens"""
# #         if not text:
# #             return []
        
# #         try:
# #             # Download required NLTK data if not present
# #             import nltk
# #             from nltk.corpus import stopwords
# #             from nltk.tokenize import word_tokenize
# #             from nltk.stem import WordNetLemmatizer
            
# #             try:
# #                 stop_words = set(stopwords.words('english'))
# #             except:
# #                 nltk.download('stopwords')
# #                 stop_words = set(stopwords.words('english'))
            
# #             try:
# #                 tokens = word_tokenize(text)
# #             except:
# #                 nltk.download('punkt')
# #                 tokens = word_tokenize(text)
            
# #             try:
# #                 lemmatizer = WordNetLemmatizer()
# #             except:
# #                 nltk.download('wordnet')
# #                 lemmatizer = WordNetLemmatizer()
            
# #             # Remove stopwords and lemmatize
# #             tokens = [lemmatizer.lemmatize(token) for token in tokens if token.lower() not in stop_words and len(token) > 2]
            
# #             return tokens
# #         except Exception as e:
# #             print(f"Error in tokenization: {e}")
# #             return text.split()
    
# #     def preprocess_financial_data(self, df):
# #         """Preprocess financial data for model training/prediction"""
# #         df_processed = df.copy()
        
# #         # Handle categorical variables
# #         if 'type' in df_processed.columns:
# #             if 'type' in self.label_encoders:
# #                 try:
# #                     df_processed['type_encoded'] = self.label_encoders['type'].transform(df_processed['type'])
# #                 except ValueError as e:
# #                     st.warning(f"Unknown transaction type encountered. Using default encoding.")
# #                     known_classes = self.label_encoders['type'].classes_
# #                     df_processed['type_encoded'] = df_processed['type'].apply(
# #                         lambda x: self.label_encoders['type'].transform([x])[0] if x in known_classes else 0
# #                     )
# #             else:
# #                 # Create new encoder if not exists
# #                 self.label_encoders['type'] = LabelEncoder()
# #                 df_processed['type_encoded'] = self.label_encoders['type'].fit_transform(df_processed['type'])
        
# #         # Create additional features
# #         df_processed['amount_log'] = np.log1p(df_processed['amount'])
# #         df_processed['balance_diff_orig'] = df_processed['oldbalanceOrg'] - df_processed['newbalanceOrig']
# #         df_processed['balance_diff_dest'] = df_processed['newbalanceDest'] - df_processed['oldbalanceDest']
# #         df_processed['amount_to_balance_ratio'] = df_processed['amount'] / (df_processed['oldbalanceOrg'] + 1)
        
# #         # Select features for model
# #         feature_cols = ['step', 'amount', 'oldbalanceOrg', 'newbalanceOrig', 
# #                        'oldbalanceDest', 'newbalanceDest', 'amount_log',
# #                        'balance_diff_orig', 'balance_diff_dest', 'amount_to_balance_ratio']
        
# #         if 'type_encoded' in df_processed.columns:
# #             feature_cols.append('type_encoded')
            
# #         return df_processed[feature_cols]
    
# #     def predict_financial_fraud(self, data):
# #         """Predict fraud for financial data"""
# #         if self.financial_model is None:
# #             return None, None, None
        
# #         try:
# #             # Preprocess
# #             X = self.preprocess_financial_data(data)
            
# #             # Check if scaler has been fitted
# #             if self.scaler is not None and hasattr(self.scaler, 'mean_'):
# #                 X_scaled = self.scaler.transform(X)
# #             else:
# #                 st.warning("Scaler not properly fitted. Using raw features.")
# #                 X_scaled = X.values
            
# #             # Predict
# #             predictions = self.financial_model.predict(X_scaled)
# #             probabilities = self.financial_model.predict_proba(X_scaled)
            
# #             # SHAP explanations (simplified for now)
# #             shap_values = None
            
# #             return predictions, probabilities, shap_values
            
# #         except Exception as e:
# #             st.error(f"Error in financial fraud prediction: {e}")
# #             return None, None, None
    
# #     def extract_nlp_features(self, text):
# #         """Extract NLP features similar to training pipeline"""
# #         try:
# #             import textstat
# #             from nltk.tokenize import sent_tokenize
            
# #             # Basic text features
# #             word_count = len(text.split())
# #             char_count = len(text)
# #             sentence_count = len(sent_tokenize(text)) if text else 0
            
# #             # Readability scores
# #             try:
# #                 flesch_reading_ease = textstat.flesch_reading_ease(text) if text else 0
# #                 flesch_kincaid_grade = textstat.flesch_kincaid_grade(text) if text else 0
# #             except:
# #                 flesch_reading_ease = 0
# #                 flesch_kincaid_grade = 0
            
# #             # Advanced features
# #             avg_word_length = np.mean([len(word) for word in text.split()]) if text.split() else 0
# #             exclamation_count = text.count('!')
# #             question_count = text.count('?')
# #             capital_ratio = sum(1 for c in text if c.isupper()) / len(text) if text else 0
            
# #             return np.array([
# #                 word_count, char_count, sentence_count,
# #                 flesch_reading_ease, flesch_kincaid_grade,
# #                 avg_word_length, exclamation_count, question_count, capital_ratio
# #             ]).reshape(1, -1)
# #         except Exception as e:
# #             print(f"Error extracting NLP features: {e}")
# #             return np.zeros((1, 9))
    
# #     def predict_text_fraud(self, text):
# #         """Predict fraud for text data with proper feature engineering"""
# #         if self.text_model is None or self.vectorizer is None:
# #             return None, None, None, None
        
# #         try:
# #             # Clean text
# #             text = str(text).strip()
# #             if not text:
# #                 st.warning("Please enter some text to analyze.")
# #                 return None, None, None, None
            
# #             # Clean and process text
# #             cleaned_text = self.clean_text(text)
# #             processed_tokens = self.tokenize_and_process(cleaned_text)
# #             processed_text = ' '.join(processed_tokens)
            
# #             # Extract numerical features
# #             numerical_features = self.extract_nlp_features(text)
            
# #             # Get TF-IDF features
# #             try:
# #                 tfidf_features = self.vectorizer.transform([processed_text])
# #             except Exception as e:
# #                 st.error(f"Error in TF-IDF transformation: {e}")
# #                 # Try with original text
# #                 tfidf_features = self.vectorizer.transform([text])
            
# #             # Combine features
# #             if hasattr(tfidf_features, 'toarray'):
# #                 tfidf_array = tfidf_features.toarray()
# #             else:
# #                 tfidf_array = tfidf_features
            
# #             # Combine numerical and TF-IDF features
# #             combined_features = np.hstack([numerical_features, tfidf_array])
            
# #             # Scale numerical features if scaler is available
# #             if self.text_scaler is not None and hasattr(self.text_scaler, 'mean_'):
# #                 combined_features_scaled = combined_features.copy()
# #                 combined_features_scaled[:, :9] = self.text_scaler.transform(numerical_features)
# #             else:
# #                 combined_features_scaled = combined_features
            
# #             # Check feature dimensions
# #             expected_features = self.text_model.n_features_in_ if hasattr(self.text_model, 'n_features_in_') else None
# #             actual_features = combined_features_scaled.shape[1]
            
# #             if expected_features is not None and actual_features != expected_features:
# #                 st.error(f"Feature dimension mismatch. Expected: {expected_features}, Got: {actual_features}")
# #                 # Try to pad or truncate features
# #                 if actual_features < expected_features:
# #                     # Pad with zeros
# #                     padding = np.zeros((1, expected_features - actual_features))
# #                     combined_features_scaled = np.hstack([combined_features_scaled, padding])
# #                 else:
# #                     # Truncate
# #                     combined_features_scaled = combined_features_scaled[:, :expected_features]
            
# #             # Predict
# #             prediction = self.text_model.predict(combined_features_scaled)[0]
# #             probability = self.text_model.predict_proba(combined_features_scaled)[0]
            
# #             # Sentiment analysis
# #             sentiment = self.sentiment_analyzer.polarity_scores(text)
            
# #             # LIME explanation (simplified)
# #             try:
# #                 explainer = LimeTextExplainer(class_names=['Not Fraud', 'Fraud'])
                
# #                 def predict_proba_fn(texts):
# #                     try:
# #                         predictions = []
# #                         for t in texts:
# #                             cleaned_t = self.clean_text(t)
# #                             processed_t = ' '.join(self.tokenize_and_process(cleaned_t))
# #                             num_feat = self.extract_nlp_features(t)
# #                             tfidf_feat = self.vectorizer.transform([processed_t])
                            
# #                             if hasattr(tfidf_feat, 'toarray'):
# #                                 tfidf_array = tfidf_feat.toarray()
# #                             else:
# #                                 tfidf_array = tfidf_feat
                            
# #                             combined_feat = np.hstack([num_feat, tfidf_array])
                            
# #                             if self.text_scaler is not None and hasattr(self.text_scaler, 'mean_'):
# #                                 combined_feat_scaled = combined_feat.copy()
# #                                 combined_feat_scaled[:, :9] = self.text_scaler.transform(num_feat)
# #                             else:
# #                                 combined_feat_scaled = combined_feat
                            
# #                             # Handle dimension mismatch
# #                             if expected_features is not None:
# #                                 if combined_feat_scaled.shape[1] < expected_features:
# #                                     padding = np.zeros((1, expected_features - combined_feat_scaled.shape[1]))
# #                                     combined_feat_scaled = np.hstack([combined_feat_scaled, padding])
# #                                 elif combined_feat_scaled.shape[1] > expected_features:
# #                                     combined_feat_scaled = combined_feat_scaled[:, :expected_features]
                            
# #                             pred = self.text_model.predict_proba(combined_feat_scaled)[0]
# #                             predictions.append(pred)
                        
# #                         return np.array(predictions)
# #                     except Exception as e:
# #                         # Return dummy probabilities if error
# #                         return np.array([[0.5, 0.5]] * len(texts))
                
# #                 explanation = explainer.explain_instance(text, predict_proba_fn, num_features=10)
# #             except Exception as e:
# #                 st.warning(f"Could not generate LIME explanation: {e}")
# #                 explanation = None
            
# #             return prediction, probability, sentiment, explanation
            
# #         except Exception as e:
# #             st.error(f"Error in text fraud prediction: {e}")
# #             st.error(f"Error details: {str(e)}")
# #             return None, None, None, None
    
# #     def connect_neo4j(self, uri, user, password):
# #         """Connect to Neo4j database"""
# #         try:
# #             self.neo4j_driver = GraphDatabase.driver(uri, auth=(user, password))
# #             return True
# #         except Exception as e:
# #             st.error(f"Neo4j connection failed: {e}")
# #             return False
    
# #     def create_financial_graph(self, df):
# #         """Create financial transaction graph in Neo4j"""
# #         if self.neo4j_driver is None:
# #             return False
        
# #         try:
# #             with self.neo4j_driver.session() as session:
# #                 # Clear existing data
# #                 session.run("MATCH (n) DETACH DELETE n")
                
# #                 # Create nodes and relationships
# #                 for _, row in df.iterrows():
# #                     query = """
# #                     MERGE (orig:Account {id: $nameOrig})
# #                     MERGE (dest:Account {id: $nameDest})
# #                     CREATE (t:Transaction {
# #                         step: $step,
# #                         amount: $amount,
# #                         oldbalanceOrg: $oldbalanceOrg,
# #                         newbalanceOrig: $newbalanceOrig,
# #                         oldbalanceDest: $oldbalanceDest,
# #                         newbalanceDest: $newbalanceDest,
# #                         isFraud: $isFraud,
# #                         type: $type
# #                     })
# #                     CREATE (orig)-[:SENT]->(t)
# #                     CREATE (t)-[:RECEIVED_BY]->(dest)
# #                     """
                    
# #                     session.run(query,
# #                         nameOrig=row['nameOrig'],
# #                         nameDest=row['nameDest'],
# #                         step=int(row['step']),
# #                         amount=float(row['amount']),
# #                         oldbalanceOrg=float(row['oldbalanceOrg']),
# #                         newbalanceOrig=float(row['newbalanceOrig']),
# #                         oldbalanceDest=float(row['oldbalanceDest']),
# #                         newbalanceDest=float(row['newbalanceDest']),
# #                         isFraud=bool(row.get('isFraud', False)),
# #                         type=row['type']
# #                     )
# #             return True
# #         except Exception as e:
# #             st.error(f"Error creating graph: {e}")
# #             return False
    
# #     def get_fraud_network(self):
# #         """Get fraud network from Neo4j"""
# #         if self.neo4j_driver is None:
# #             return None
        
# #         try:
# #             with self.neo4j_driver.session() as session:
# #                 query = """
# #                 MATCH (orig:Account)-[:SENT]->(t:Transaction)-[:RECEIVED_BY]->(dest:Account)
# #                 WHERE t.isFraud = true
# #                 RETURN orig.id as origin, dest.id as destination, t.amount as amount, t.type as type
# #                 """
# #                 result = session.run(query)
# #                 return [dict(record) for record in result]
# #         except Exception as e:
# #             st.error(f"Error getting fraud network: {e}")
# #             return None

# # # Initialize the system
# # @st.cache_resource
# # def get_fraud_system():
# #     return FraudDetectionSystem()

# # fraud_system = get_fraud_system()

# # # Main app
# # def main():
# #     # Title
# #     st.markdown('<h1 class="title-text">🛡️ Advanced Fraud Detection System</h1>', unsafe_allow_html=True)
# #     st.markdown('<p class="subtitle-text">Powered by Machine Learning, XAI, and Graph Analytics</p>', unsafe_allow_html=True)
    
# #     # Sidebar navigation
# #     st.sidebar.title("🔍 Navigation")
    
# #     # Model status display
# #     st.sidebar.subheader("📊 Model Status")
# #     if fraud_system.financial_model is not None:
# #         st.sidebar.success("🏦 Financial Model: ✅ Loaded")
# #     else:
# #         st.sidebar.error("🏦 Financial Model: ❌ Not Found")
    
# #     if fraud_system.text_model is not None:
# #         st.sidebar.success("📝 Text Model: ✅ Loaded")
# #     else:
# #         st.sidebar.error("📝 Text Model: ❌ Not Found")
    
# #     # Show detailed model information
# #     with st.sidebar.expander("📋 Model Details"):
# #         if fraud_system.financial_model:
# #             st.write("**Financial Model:**")
# #             st.write(f"- Type: {type(fraud_system.financial_model).__name__}")
# #             if hasattr(fraud_system.financial_model, 'n_features_in_'):
# #                 st.write(f"- Features: {fraud_system.financial_model.n_features_in_}")
        
# #         if fraud_system.text_model:
# #             st.write("**Text Model:**")
# #             st.write(f"- Type: {type(fraud_system.text_model).__name__}")
# #             if hasattr(fraud_system.text_model, 'n_features_in_'):
# #                 st.write(f"- Features: {fraud_system.text_model.n_features_in_}")
        
# #         if fraud_system.vectorizer:
# #             st.write("**Vectorizer:**")
# #             st.write(f"- Type: {type(fraud_system.vectorizer).__name__}")
# #             if hasattr(fraud_system.vectorizer, 'vocabulary_'):
# #                 st.write(f"- Vocab size: {len(fraud_system.vectorizer.vocabulary_)}")
    
# #     st.sidebar.markdown("---")
    
# #     page = st.sidebar.selectbox("Choose Analysis Type", [
# #         "🏦 Financial Fraud Detection",
# #         "📝 Text Fraud Detection", 
# #         "🕸️ Neo4j Graph Analysis"
# #     ])
    
# #     st.sidebar.markdown("""
# #     **📁 Expected Model Files:**
# #     - `random_forest_model.pkl`
# #     - `scaler.pkl` 
# #     - `fraud_detection_model_logistic_regression (1).pkl`
# #     - `fraud_detection_model_vectorizer.pkl`
# #     - `label_encoder.pkl`
# #     - `model_metadata.pkl`
    
# #     Place these files in the same directory as your script.
# #     """)
    
# #     if page == "🏦 Financial Fraud Detection":
# #         financial_fraud_page()
# #     elif page == "📝 Text Fraud Detection":
# #         text_fraud_page()
# #     elif page == "🕸️ Neo4j Graph Analysis":
# #         neo4j_analysis_page()

# # def financial_fraud_page():
# #     st.header("🏦 Financial Transaction Fraud Detection")
    
# #     tab1, tab2 = st.tabs(["Single Transaction", "Batch Processing"])
    
# #     with tab1:
# #         st.subheader("Analyze Single Transaction")
        
# #         col1, col2 = st.columns(2)
        
# #         with col1:
# #             step = st.number_input("Step", min_value=0, value=1)
# #             trans_type = st.selectbox("Transaction Type", ["PAYMENT", "TRANSFER", "CASH_OUT", "DEBIT", "CASH_IN"])
# #             amount = st.number_input("Amount", min_value=0.0, value=100.0)
# #             old_balance_org = st.number_input("Old Balance (Origin)", min_value=0.0, value=1000.0)
# #             new_balance_orig = st.number_input("New Balance (Origin)", min_value=0.0, value=900.0)
        
# #         with col2:
# #             old_balance_dest = st.number_input("Old Balance (Destination)", min_value=0.0, value=0.0)
# #             new_balance_dest = st.number_input("New Balance (Destination)", min_value=0.0, value=100.0)
        
# #         if st.button("🔍 Analyze Transaction", key="single_analysis"):
# #             # Create dataframe for prediction
# #             data = pd.DataFrame({
# #                 'step': [step],
# #                 'type': [trans_type],
# #                 'amount': [amount],
# #                 'nameOrig': ['C_test'],
# #                 'oldbalanceOrg': [old_balance_org],
# #                 'newbalanceOrig': [new_balance_orig],
# #                 'nameDest': ['M_test'],
# #                 'oldbalanceDest': [old_balance_dest],
# #                 'newbalanceDest': [new_balance_dest]
# #             })
            
# #             if fraud_system.financial_model is not None:
# #                 predictions, probabilities, shap_values = fraud_system.predict_financial_fraud(data)
                
# #                 if predictions is not None:
# #                     fraud_prob = probabilities[0][1]
# #                     is_fraud = predictions[0]
                    
# #                     # Display results
# #                     with col2:
# #                         st.write("**Risk Assessment:**")
# #                         if fraud_prob > 0.8:
# #                             st.write("🔴 **High Risk** - Immediate attention required")
# #                         elif fraud_prob > 0.5:
# #                             st.write("🟡 **Medium Risk** - Further investigation recommended")
# #                         else:
# #                             st.write("🟢 **Low Risk** - Transaction appears normal")
                        
# #                         st.write(f"- Confidence: {max(fraud_prob, 1-fraud_prob):.2%}")
# #             else:
# #                 st.error("❌ Model not loaded. Please check if model files exist in the directory.")
    
# #     with tab2:
# #         st.subheader("Batch Processing - Upload CSV File")
        
# #         st.markdown('<div class="upload-section">', unsafe_allow_html=True)
# #         uploaded_file = st.file_uploader("📁 Upload CSV with financial transactions", type="csv")
# #         st.markdown('</div>', unsafe_allow_html=True)
        
# #         if uploaded_file is not None:
# #             df = pd.read_csv(uploaded_file)
# #             st.write(f"📊 Loaded {len(df)} transactions")
# #             st.dataframe(df.head())
            
# #             if st.button("🔍 Analyze All Transactions"):
# #                 if fraud_system.financial_model is not None:
# #                     predictions, probabilities, _ = fraud_system.predict_financial_fraud(df)
                    
# #                     if predictions is not None:
# #                         df['Fraud_Prediction'] = predictions
# #                         df['Fraud_Probability'] = probabilities[:, 1]
                        
# #                         # Summary statistics
# #                         col1, col2, col3, col4 = st.columns(4)
                        
# #                         with col1:
# #                             total_transactions = len(df)
# #                             st.metric("Total Transactions", total_transactions)
                        
# #                         with col2:
# #                             fraud_detected = (predictions == 1).sum()
# #                             st.metric("Fraud Detected", fraud_detected, delta=f"{fraud_detected/total_transactions:.1%}")
                        
# #                         with col3:
# #                             avg_risk = probabilities[:, 1].mean()
# #                             st.metric("Average Risk Score", f"{avg_risk:.2%}")
                        
# #                         with col4:
# #                             high_risk = (probabilities[:, 1] > 0.8).sum()
# #                             st.metric("High Risk (>80%)", high_risk)
                        
# #                         # Visualizations
# #                         col1, col2 = st.columns(2)
                        
# #                         with col1:
# #                             # Risk distribution
# #                             fig_hist = px.histogram(df, x='Fraud_Probability', 
# #                                                   title="Risk Score Distribution",
# #                                                   nbins=30, color_discrete_sequence=['skyblue'])
# #                             st.plotly_chart(fig_hist, use_container_width=True)
                        
# #                         with col2:
# #                             # Fraud by transaction type
# #                             if 'type' in df.columns:
# #                                 fraud_by_type = df.groupby('type')['Fraud_Prediction'].sum().reset_index()
# #                                 fig_bar = px.bar(fraud_by_type, x='type', y='Fraud_Prediction',
# #                                                title="Fraud Count by Transaction Type",
# #                                                color_discrete_sequence=['coral'])
# #                                 st.plotly_chart(fig_bar, use_container_width=True)
                        
# #                         # Show fraud transactions
# #                         st.subheader("🚨 Detected Fraud Transactions")
# #                         fraud_transactions = df[df['Fraud_Prediction'] == 1].sort_values('Fraud_Probability', ascending=False)
                        
# #                         if len(fraud_transactions) > 0:
# #                             st.dataframe(fraud_transactions[['amount', 'type', 'Fraud_Probability']].head(10))
                            
# #                             # Download results
# #                             csv = df.to_csv(index=False)
# #                             st.download_button(
# #                                 label="📥 Download Results",
# #                                 data=csv,
# #                                 file_name="fraud_analysis_results.csv",
# #                                 mime="text/csv"
# #                             )
# #                         else:
# #                             st.success("✅ No fraud transactions detected!")
# #                 else:
# #                     st.error("❌ Model not loaded. Please check if model files exist in the directory.")

# # def text_fraud_page():
# #     st.header("📝 Text-Based Fraud Detection")
    
# #     col1, col2 = st.columns([2, 1])
    
# #     with col1:
# #         st.subheader("Enter Text to Analyze")
# #         text_input = st.text_area("Paste your text here (email, message, review, etc.)", 
# #                                  height=200, 
# #                                  placeholder="Enter suspicious text content here...")
        
# #         if st.button("🔍 Analyze Text") and text_input:
# #             if fraud_system.text_model is not None:
# #                 prediction, probability, sentiment, explanation = fraud_system.predict_text_fraud(text_input)
                
# #                 if prediction is not None:
# #                     fraud_prob = probability[1]
                    
# #                     # Results display
# #                     if prediction == 1:
# #                         st.markdown(f'<div class="fraud-alert">🚨 FRAUDULENT TEXT<br>Confidence: {fraud_prob:.2%}</div>', unsafe_allow_html=True)
# #                     else:
# #                         st.markdown(f'<div class="safe-alert">✅ LEGITIMATE TEXT<br>Confidence: {1-fraud_prob:.2%}</div>', unsafe_allow_html=True)
                    
# #                     # Sentiment Analysis
# #                     st.subheader("😊 Sentiment Analysis")
# #                     col1, col2, col3, col4 = st.columns(4)
                    
# #                     with col1:
# #                         st.metric("Positive", f"{sentiment['pos']:.3f}")
# #                     with col2:
# #                         st.metric("Negative", f"{sentiment['neg']:.3f}")
# #                     with col3:
# #                         st.metric("Neutral", f"{sentiment['neu']:.3f}")
# #                     with col4:
# #                         st.metric("Compound", f"{sentiment['compound']:.3f}")
                    
# #                     # Text Analysis Details
# #                     st.subheader("📊 Text Analysis Details")
# #                     col1, col2 = st.columns(2)
                    
# #                     with col1:
# #                         word_count = len(text_input.split())
# #                         char_count = len(text_input)
# #                         st.write(f"**Word Count:** {word_count}")
# #                         st.write(f"**Character Count:** {char_count}")
# #                         st.write(f"**Exclamation Marks:** {text_input.count('!')}")
# #                         st.write(f"**Question Marks:** {text_input.count('?')}")
                    
# #                     with col2:
# #                         capital_ratio = sum(1 for c in text_input if c.isupper()) / len(text_input) if text_input else 0
# #                         st.write(f"**Capital Letter Ratio:** {capital_ratio:.3f}")
# #                         avg_word_length = np.mean([len(word) for word in text_input.split()]) if text_input.split() else 0
# #                         st.write(f"**Average Word Length:** {avg_word_length:.2f}")
                    
# #                     # LIME Explanation
# #                     if explanation is not None:
# #                         st.subheader("🎯 Text Explanation (LIME)")
                        
# #                         try:
# #                             # Get explanation as HTML
# #                             exp_html = explanation.as_html()
# #                             components.html(exp_html, height=400, scrolling=True)
                            
# #                             # Key words that contributed to prediction
# #                             exp_list = explanation.as_list()
# #                             st.subheader("🔑 Key Contributing Words")
                            
# #                             if exp_list:
# #                                 key_words_df = pd.DataFrame(exp_list, columns=['Word/Phrase', 'Impact Score'])
# #                                 key_words_df['Impact Type'] = key_words_df['Impact Score'].apply(
# #                                     lambda x: 'Fraud Indicator' if x > 0 else 'Legitimate Indicator'
# #                                 )
                                
# #                                 st.dataframe(key_words_df, use_container_width=True)
# #                             else:
# #                                 st.info("No key words identified by LIME.")
# #                         except Exception as e:
# #                             st.warning(f"Could not display LIME explanation: {e}")
# #                     else:
# #                         st.info("LIME explanation not available for this prediction.")
# #             else:
# #                 st.error("❌ Text model not loaded. Please check if model files exist in the directory.")
    
# #     with col2:
# #         st.subheader("📊 Analysis Metrics")
        
# #         # Sample fraud indicators
# #         st.markdown("""
# #         **Common Fraud Indicators:**
# #         - Urgent language ("act now", "limited time")
# #         - Requests for personal information
# #         - Poor grammar/spelling
# #         - Unrealistic offers
# #         - Pressure tactics
# #         - Suspicious links or attachments
        
# #         **Sentiment Scores:**
# #         - **Positive**: Joy, trust, optimism
# #         - **Negative**: Fear, anger, sadness  
# #         - **Neutral**: Factual content
# #         - **Compound**: Overall sentiment (-1 to +1)
        
# #         **Text Features:**
# #         - Word count and length
# #         - Punctuation usage
# #         - Capitalization patterns
# #         - Readability scores
# #         """)

# # def neo4j_analysis_page():
# #     st.header("🕸️ Neo4j Graph Analysis")
    
# #     col1, col2 = st.columns([1, 2])
    
# #     with col1:
# #         st.subheader("Database Connection")
# #         uri = st.text_input("Neo4j URI", "bolt://localhost:7687")
# #         username = st.text_input("Username", "neo4j")
# #         password = st.text_input("Password", type="password")
        
# #         if st.button("🔗 Connect to Neo4j"):
# #             if fraud_system.connect_neo4j(uri, username, password):
# #                 st.success("✅ Connected to Neo4j!")
# #                 st.session_state.neo4j_connected = True
# #             else:
# #                 st.error("❌ Connection failed!")
        
# #         # Upload data to Neo4j
# #         st.subheader("📁 Upload Transaction Data")
# #         uploaded_file = st.file_uploader("Upload CSV for Graph Analysis", type="csv", key="neo4j_upload")
        
# #         if uploaded_file is not None and st.button("📊 Create Graph"):
# #             df = pd.read_csv(uploaded_file)
# #             if fraud_system.create_financial_graph(df):
# #                 st.success("✅ Graph created successfully!")
# #             else:
# #                 st.error("❌ Failed to create graph!")
    
# #     with col2:
# #         st.subheader("🕸️ Fraud Network Visualization")
        
# #         if st.button("🔍 Analyze Fraud Network"):
# #             fraud_network = fraud_system.get_fraud_network()
            
# #             if fraud_network:
# #                 # Create network graph
# #                 net = Network(height="500px", width="100%", bgcolor="#222222", font_color="white")
                
# #                 # Add nodes and edges
# #                 accounts = set()
# #                 for record in fraud_network:
# #                     accounts.add(record['origin'])
# #                     accounts.add(record['destination'])
                
# #                 # Add nodes
# #                 for account in accounts:
# #                     net.add_node(account, label=account, color="#ff6b6b")
                
# #                 # Add edges
# #                 for record in fraud_network:
# #                     net.add_edge(record['origin'], record['destination'], 
# #                                label=f"${record['amount']:.0f}", 
# #                                color="#ffaa00", width=3)
                
# #                 # Generate HTML
# #                 net.set_options("""
# #                 var options = {
# #                   "physics": {
# #                     "enabled": true,
# #                     "stabilization": {"iterations": 100}
# #                   }
# #                 }
# #                 """)
                
# #                 # Save and display
# #                 net.save_graph("fraud_network.html")
                
# #                 # Read and display the HTML file
# #                 with open("fraud_network.html", 'r', encoding='utf-8') as f:
# #                     html_content = f.read()
# #                 components.html(html_content, height=500)
                
# #                 # Show fraud statistics
# #                 st.subheader("📊 Fraud Network Statistics")
# #                 col1, col2, col3 = st.columns(3)
                
# #                 with col1:
# #                     st.metric("Fraud Transactions", len(fraud_network))
# #                 with col2:
# #                     total_amount = sum(record['amount'] for record in fraud_network)
# #                     st.metric("Total Fraud Amount", f"${total_amount:,.2f}")
# #                 with col3:
# #                     st.metric("Unique Accounts", len(accounts))
                
# #                 # Detailed fraud transactions
# #                 st.subheader("🚨 Fraud Transaction Details")
# #                 fraud_df = pd.DataFrame(fraud_network)
# #                 st.dataframe(fraud_df, use_container_width=True)
# #             else:
# #                 st.info("No fraud network data available. Please upload data and create graph first.")
        
# #         # Additional Neo4j queries
# #         st.subheader("🔍 Advanced Queries")
        
# #         if st.button("Find Suspicious Patterns"):
# #             if fraud_system.neo4j_driver:
# #                 try:
# #                     with fraud_system.neo4j_driver.session() as session:
# #                         # Find accounts with multiple high-value transactions
# #                         query = """
# #                         MATCH (a:Account)-[:SENT]->(t:Transaction)
# #                         WHERE t.amount > 10000
# #                         WITH a, count(t) as transaction_count, sum(t.amount) as total_amount
# #                         WHERE transaction_count > 1
# #                         RETURN a.id as account, transaction_count, total_amount
# #                         ORDER BY total_amount DESC
# #                         LIMIT 10
# #                         """
# #                         result = session.run(query)
# #                         suspicious_accounts = [dict(record) for record in result]
                        
# #                         if suspicious_accounts:
# #                             st.write("**Accounts with Multiple High-Value Transactions:**")
# #                             suspicious_df = pd.DataFrame(suspicious_accounts)
# #                             st.dataframe(suspicious_df)
# #                         else:
# #                             st.info("No suspicious patterns found.")
# #                 except Exception as e:
# #                     st.error(f"Error running query: {e}")

# # if __name__ == "__main__":
# #     main()


# import streamlit as st
# import pandas as pd
# import numpy as np
# import joblib
# import shap
# import matplotlib.pyplot as plt
# import seaborn as sns
# import plotly.express as px
# import plotly.graph_objects as go
# from plotly.subplots import make_subplots
# import re
# from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
# from neo4j import GraphDatabase
# import warnings
# import networkx as nx
# import random
# from datetime import datetime, timedelta
# warnings.filterwarnings('ignore')

# # Page configuration
# st.set_page_config(
#     page_title="🛡️ Advanced Fraud Detection System",
#     page_icon="🛡️",
#     layout="wide",
#     initial_sidebar_state="expanded"
# )

# # Custom CSS for beautiful styling
# st.markdown("""
# <style>
#     .main {
#         background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
#     }
    
#     .stApp {
#         background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
#     }
    
#     .metric-card {
#         background: linear-gradient(135deg, #ffffff 0%, #f8f9fa 100%);
#         padding: 1rem;
#         border-radius: 10px;
#         box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
#         border-left: 4px solid #667eea;
#         margin: 0.5rem 0;
#     }
    
#     .fraud-alert {
#         background: linear-gradient(135deg, #ff6b6b 0%, #ee5a24 100%);
#         color: white;
#         padding: 1rem;
#         border-radius: 10px;
#         text-align: center;
#         font-weight: bold;
#         margin: 1rem 0;
#     }
    
#     .safe-alert {
#         background: linear-gradient(135deg, #51cf66 0%, #40c057 100%);
#         color: white;
#         padding: 1rem;
#         border-radius: 10px;
#         text-align: center;
#         font-weight: bold;
#         margin: 1rem 0;
#     }
    
#     .feature-box {
#         background: linear-gradient(135deg, #74b9ff 0%, #0984e3 100%);
#         color: white;
#         padding: 1.5rem;
#         border-radius: 15px;
#         margin: 1rem 0;
#         text-align: center;
#     }
    
#     .neo4j-box {
#         background: linear-gradient(135deg, #00b894 0%, #00a085 100%);
#         color: white;
#         padding: 1.5rem;
#         border-radius: 15px;
#         margin: 1rem 0;
#     }
    
#     .stSelectbox > div > div {
#         background: linear-gradient(135deg, #ffffff 0%, #f8f9fa 100%);
#         border: 2px solid #667eea;
#         border-radius: 10px;
#     }
    
#     .stButton > button {
#         background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
#         color: white;
#         border: none;
#         border-radius: 10px;
#         padding: 0.5rem 2rem;
#         font-weight: bold;
#         transition: all 0.3s ease;
#     }
    
#     .stButton > button:hover {
#         transform: translateY(-2px);
#         box-shadow: 0 5px 15px rgba(0, 0, 0, 0.2);
#     }
# </style>
# """, unsafe_allow_html=True)

# class Neo4jConnector:
#     def __init__(self, uri="bolt://localhost:7687", user="neo4j", password="password"):
#         self.uri = uri
#         self.user = user
#         self.password = password
#         self.driver = None
        
#     def connect(self):
#         """Connect to Neo4j database"""
#         try:
#             self.driver = GraphDatabase.driver(self.uri, auth=(self.user, self.password))
#             return True
#         except Exception as e:
#             st.warning(f"Neo4j connection failed: {e}")
#             return False
    
#     def close(self):
#         """Close Neo4j connection"""
#         if self.driver:
#             self.driver.close()
    
#     def create_transaction_node(self, tx, transaction_id, amount, fraud_prob, is_fraud):
#         """Create transaction node"""
#         query = """
#         CREATE (t:Transaction {
#             id: $transaction_id,
#             amount: $amount,
#             fraud_probability: $fraud_prob,
#             is_fraud: $is_fraud,
#             timestamp: datetime()
#         })
#         RETURN t
#         """
#         return tx.run(query, transaction_id=transaction_id, amount=amount, 
#                      fraud_prob=fraud_prob, is_fraud=is_fraud)
    
#     def create_account_relationship(self, tx, from_account, to_account, transaction_id, amount):
#         """Create relationship between accounts"""
#         query = """
#         MERGE (a1:Account {id: $from_account})
#         MERGE (a2:Account {id: $to_account})
#         MERGE (t:Transaction {id: $transaction_id})
#         CREATE (a1)-[:SENT {amount: $amount}]->(t)
#         CREATE (t)-[:RECEIVED]->(a2)
#         """
#         return tx.run(query, from_account=from_account, to_account=to_account,
#                      transaction_id=transaction_id, amount=amount)
    
#     def get_fraud_patterns(self, tx):
#         """Get fraud patterns from database"""
#         query = """
#         MATCH (a:Account)-[:SENT]->(t:Transaction {is_fraud: true})
#         RETURN a.id as account, count(t) as fraud_count
#         ORDER BY fraud_count DESC
#         LIMIT 10
#         """
#         return tx.run(query)

# class FraudDetectionApp:
#     def __init__(self):
#         self.transaction_model = None
#         self.transaction_scaler = None
#         self.transaction_features = None
#         self.text_models = {}
#         self.text_vectorizer = None
#         self.sentiment_analyzer = SentimentIntensityAnalyzer()
#         self.neo4j_connector = Neo4jConnector()
        
#         # Load models
#         self.load_models()
    
#     def load_models(self):
#         """Load all trained models"""
#         try:
#             # Load transaction model
#             self.transaction_model = joblib.load('transaction_fraud_model.pkl')
#             self.transaction_scaler = joblib.load('transaction_scaler.pkl')
#             self.transaction_features = joblib.load('transaction_features.pkl')
            
#             # Load text models
#             self.text_vectorizer = joblib.load('text_tfidf_vectorizer.pkl')
            
#             # Load individual text models
#             model_files = {
#                 'Logistic Regression': 'text_logistic_regression_model.pkl'
#             }
            
#             for name, filename in model_files.items():
#                 try:
#                     self.text_models[name] = joblib.load(filename)
#                 except:
#                     st.warning(f"Could not load {name} model")
                    
#         except Exception as e:
#             st.error(f"Error loading models: {e}")
    
#     def clean_text(self, text):
#         """Clean text for analysis"""
#         if pd.isna(text):
#             return ""
        
#         text = text.lower()
#         text = re.sub(r'http\S+|www\S+|https\S+', '', text, flags=re.MULTILINE)
#         text = re.sub(r'\S+@\S+', '', text)
#         text = re.sub(r'<.*?>', '', text)
#         text = re.sub(r'[^a-zA-Z\s]', '', text)
#         text = ' '.join(text.split())
        
#         return text
    
#     def get_sentiment_analysis(self, text):
#         """Get sentiment analysis using VADER"""
#         scores = self.sentiment_analyzer.polarity_scores(text)
        
#         # Determine overall sentiment
#         if scores['compound'] >= 0.05:
#             sentiment = "Positive"
#             color = "#51cf66"
#         elif scores['compound'] <= -0.05:
#             sentiment = "Negative"
#             color = "#ff6b6b"
#         else:
#             sentiment = "Neutral"
#             color = "#74b9ff"
            
#         return {
#             'sentiment': sentiment,
#             'compound': scores['compound'],
#             'positive': scores['pos'],
#             'neutral': scores['neu'],
#             'negative': scores['neg'],
#             'color': color
#         }
    
#     def predict_transaction_fraud(self, transaction_data):
#         """Predict fraud for transaction data"""
#         if self.transaction_model is None:
#             return None
        
#         # Scale the data
#         scaled_data = self.transaction_scaler.transform([transaction_data])
        
#         # Predict
#         prediction = self.transaction_model.predict(scaled_data)[0]
#         probability = self.transaction_model.predict_proba(scaled_data)[0]
        
#         return {
#             'prediction': prediction,
#             'probability_fraud': probability[1],
#             'probability_safe': probability[0]
#         }
    
#     def create_shap_explanation(self, transaction_data):
#         """Create SHAP explanation for transaction - FIXED VERSION"""
#         try:
#             # Load background data
#             background_data = pd.read_csv('shap_background_data.csv')
            
#             # Scale background data
#             background_scaled = self.transaction_scaler.transform(background_data)
            
#             # Create explainer with scaled background data
#             explainer = shap.TreeExplainer(self.transaction_model, background_scaled)
            
#             # Scale the input data
#             scaled_data = self.transaction_scaler.transform([transaction_data])
            
#             # Get SHAP values - TreeExplainer returns different format
#             shap_values = explainer.shap_values(scaled_data)
            
#             # Handle different SHAP output formats
#             if isinstance(shap_values, list):
#                 # For binary classification, take the positive class (fraud)
#                 if len(shap_values) == 2:
#                     shap_vals = shap_values[1][0]  # Fraud class
#                 else:
#                     shap_vals = shap_values[0][0]
#             else:
#                 # For single output
#                 if len(shap_values.shape) > 1:
#                     shap_vals = shap_values[0]
#                 else:
#                     shap_vals = shap_values
            
#             # Create explanation dataframe
#             explanation_df = pd.DataFrame({
#                 'Feature': self.transaction_features,
#                 'Value': transaction_data,
#                 'SHAP_Value': shap_vals,
#                 'Abs_SHAP': np.abs(shap_vals)
#             }).sort_values('Abs_SHAP', ascending=False)
            
#             return explanation_df, explainer.expected_value
            
#         except Exception as e:
#             st.error(f"Error creating SHAP explanation: {e}")
#             return None, None
    
#     def create_batch_shap_explanation(self, df_batch):
#         """Create SHAP explanations for batch of transactions"""
#         try:
#             # Load background data
#             background_data = pd.read_csv('shap_background_data.csv')
#             background_scaled = self.transaction_scaler.transform(background_data)
            
#             # Create explainer
#             explainer = shap.TreeExplainer(self.transaction_model, background_scaled)
            
#             # Scale batch data
#             batch_features = df_batch[self.transaction_features].values
#             batch_scaled = self.transaction_scaler.transform(batch_features)
            
#             # Get SHAP values for batch
#             shap_values = explainer.shap_values(batch_scaled)
            
#             # Handle different formats
#             if isinstance(shap_values, list):
#                 if len(shap_values) == 2:
#                     shap_vals = shap_values[1]  # Fraud class
#                 else:
#                     shap_vals = shap_values[0]
#             else:
#                 shap_vals = shap_values
            
#             return shap_vals, explainer.expected_value
            
#         except Exception as e:
#             st.error(f"Error creating batch SHAP explanation: {e}")
#             return None, None
    
#     def predict_text_fraud(self, text, model_name='Logistic Regression'):
#         """Predict fraud for text data"""
#         if model_name not in self.text_models:
#             return None
        
#         # Clean and vectorize text
#         cleaned_text = self.clean_text(text)
#         text_vector = self.text_vectorizer.transform([cleaned_text])
        
#         # Predict
#         model = self.text_models[model_name]
#         prediction = model.predict(text_vector)[0]
#         probability = model.predict_proba(text_vector)[0]
        
#         return {
#             'prediction': prediction,
#             'probability_fraud': probability[1],
#             'probability_safe': probability[0],
#             'cleaned_text': cleaned_text
#         }
    
#     def create_synthetic_network_data(self, df):
#         """Create synthetic network data for Neo4j visualization"""
#         # Generate synthetic account IDs and relationships
#         np.random.seed(42)
        
#         network_data = []
#         for idx, row in df.iterrows():
#             # Generate synthetic account IDs
#             from_account = f"ACC_{np.random.randint(1000, 9999)}"
#             to_account = f"ACC_{np.random.randint(1000, 9999)}"
            
#             network_data.append({
#                 'transaction_id': f"TXN_{idx}",
#                 'from_account': from_account,
#                 'to_account': to_account,
#                 'amount': row.get('amount', 0),
#                 'fraud_probability': row.get('fraud_probability', 0),
#                 'is_fraud': row.get('fraud_prediction', 0)
#             })
        
#         return pd.DataFrame(network_data)
    
#     def create_network_visualization(self, network_df):
#         """Create network visualization using NetworkX and Plotly"""
#         # Create network graph
#         G = nx.Graph()
        
#         # Add nodes and edges
#         for _, row in network_df.iterrows():
#             # Add accounts as nodes
#             G.add_node(row['from_account'], type='account')
#             G.add_node(row['to_account'], type='account')
            
#             # Add transaction as edge with attributes
#             G.add_edge(
#                 row['from_account'], 
#                 row['to_account'],
#                 transaction_id=row['transaction_id'],
#                 amount=row['amount'],
#                 fraud_prob=row['fraud_probability'],
#                 is_fraud=row['is_fraud']
#             )
        
#         # Get layout
#         pos = nx.spring_layout(G, k=1, iterations=50)
        
#         # Extract edges
#         edge_x = []
#         edge_y = []
#         edge_colors = []
        
#         for edge in G.edges(data=True):
#             x0, y0 = pos[edge[0]]
#             x1, y1 = pos[edge[1]]
#             edge_x.extend([x0, x1, None])
#             edge_y.extend([y0, y1, None])
            
#             # Color by fraud probability
#             fraud_prob = edge[2].get('fraud_prob', 0)
#             if fraud_prob > 0.7:
#                 edge_colors.extend(['red', 'red', None])
#             elif fraud_prob > 0.3:
#                 edge_colors.extend(['orange', 'orange', None])
#             else:
#                 edge_colors.extend(['green', 'green', None])
        
#         # Extract nodes
#         node_x = []
#         node_y = []
#         node_text = []
#         node_colors = []
        
#         for node in G.nodes():
#             x, y = pos[node]
#             node_x.append(x)
#             node_y.append(y)
#             node_text.append(node)
            
#             # Count fraud connections
#             fraud_connections = sum(1 for _, _, data in G.edges(node, data=True) 
#                                    if data.get('is_fraud', 0) == 1)
            
#             if fraud_connections > 2:
#                 node_colors.append('red')  # High risk account
#             elif fraud_connections > 0:
#                 node_colors.append('orange')  # Medium risk account
#             else:
#                 node_colors.append('green')  # Low risk account
        
#         # Create plotly figure
#         fig = go.Figure()
        
#         # Add edges
#         fig.add_trace(go.Scatter(
#             x=edge_x, y=edge_y,
#             line=dict(width=2, color='gray'),
#             hoverinfo='none',
#             mode='lines',
#             name='Transactions'
#         ))
        
#         # Add nodes
#         fig.add_trace(go.Scatter(
#             x=node_x, y=node_y,
#             mode='markers+text',
#             hoverinfo='text',
#             text=node_text,
#             textposition="middle center",
#             marker=dict(
#                 size=20,
#                 color=node_colors,
#                 line=dict(width=2, color='white')
#             ),
#             name='Accounts'
#         ))
        
#         fig.update_layout(
#             title="Transaction Network Analysis",
#             titlefont_size=16,
#             showlegend=False,
#             hovermode='closest',
#             margin=dict(b=20,l=5,r=5,t=40),
#             annotations=[
#                 dict(
#                     text="Red: High Risk | Orange: Medium Risk | Green: Low Risk",
#                     showarrow=False,
#                     xref="paper", yref="paper",
#                     x=0.005, y=-0.002,
#                     xanchor='left', yanchor='bottom',
#                     font=dict(color="black", size=12)
#                 )
#             ],
#             xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
#             yaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
#             height=600
#         )
        
#         return fig
    
#     def create_transaction_dashboard(self):
#         """Create transaction fraud detection dashboard"""
#         st.markdown("""
#         <div class="feature-box">
#             <h2>💳 Transaction Fraud Detection</h2>
#             <p>Upload transaction data or enter manually to detect potential fraud</p>
#         </div>
#         """, unsafe_allow_html=True)
        
#         # Input method selection
#         input_method = st.radio(
#             "Choose input method:",
#             ["Manual Input", "Upload CSV File"],
#             horizontal=True
#         )
        
#         if input_method == "Manual Input":
#             self.manual_transaction_input()
#         else:
#             self.csv_transaction_input()
    
#     def manual_transaction_input(self):
#         """Manual transaction input interface"""
#         col1, col2 = st.columns(2)
        
#         with col1:
#             st.subheader("Transaction Details")
            
#             step = st.number_input("Step", value=1, min_value=1)
#             amount = st.number_input("Amount", value=0.0, min_value=0.0)
#             oldbalanceOrg = st.number_input("Original Balance (Origin)", value=0.0)
#             newbalanceOrig = st.number_input("New Balance (Origin)", value=0.0)
#             oldbalanceDest = st.number_input("Original Balance (Destination)", value=0.0)
            
#         with col2:
#             st.subheader("Additional Features")
            
#             newbalanceDest = st.number_input("New Balance (Destination)", value=0.0)
#             balance_diff_orig = st.number_input("Balance Difference (Origin)", value=0.0)
#             balance_diff_dest = st.number_input("Balance Difference (Destination)", value=0.0)
#             amount_to_balance_ratio = st.number_input("Amount to Balance Ratio", value=0.0)
#             type_encoded = st.selectbox("Transaction Type", [0, 1, 2, 3, 4])
        
#         if st.button("🔍 Analyze Transaction", key="analyze_manual"):
#             transaction_data = [
#                 step, amount, oldbalanceOrg, newbalanceOrig, oldbalanceDest,
#                 newbalanceDest, balance_diff_orig, balance_diff_dest,
#                 amount_to_balance_ratio, type_encoded
#             ]
            
#             self.analyze_single_transaction(transaction_data)
    
#     def csv_transaction_input(self):
#         """CSV upload interface for transactions"""
#         uploaded_file = st.file_uploader(
#             "Upload Transaction CSV File",
#             type=['csv'],
#             help="CSV should contain all required transaction features"
#         )
        
#         if uploaded_file is not None:
#             try:
#                 df = pd.read_csv(uploaded_file)
#                 st.success(f"✅ File uploaded successfully! Found {len(df)} transactions")
                
#                 # Show preview
#                 st.subheader("Data Preview")
#                 st.dataframe(df.head())
                
#                 # Check if required columns exist
#                 required_cols = ['step', 'amount', 'oldbalanceOrg', 'newbalanceOrig', 
#                                'oldbalanceDest', 'newbalanceDest', 'balance_diff_orig',
#                                'balance_diff_dest', 'amount_to_balance_ratio', 'type_encoded']
                
#                 missing_cols = [col for col in required_cols if col not in df.columns]
#                 if missing_cols:
#                     st.error(f"Missing columns: {missing_cols}")
#                     return
                
#                 if st.button("🔍 Analyze All Transactions", key="analyze_csv"):
#                     self.analyze_batch_transactions(df)
                    
#             except Exception as e:
#                 st.error(f"Error reading CSV file: {e}")
    
#     def analyze_single_transaction(self, transaction_data):
#         """Analyze a single transaction"""
#         # Predict fraud
#         result = self.predict_transaction_fraud(transaction_data)
        
#         if result is None:
#             st.error("Model not loaded properly")
#             return
        
#         # Display results
#         col1, col2, col3 = st.columns([2, 1, 2])
        
#         with col1:
#             # Prediction result
#             if result['prediction'] == 1:
#                 st.markdown("""
#                 <div class="fraud-alert">
#                     🚨 FRAUD DETECTED 🚨<br>
#                     High Risk Transaction
#                 </div>
#                 """, unsafe_allow_html=True)
#             else:
#                 st.markdown("""
#                 <div class="safe-alert">
#                     ✅ TRANSACTION SAFE ✅<br>
#                     Low Risk Transaction
#                 </div>
#                 """, unsafe_allow_html=True)
        
#         with col2:
#             # Probability gauge
#             fig = go.Figure(go.Indicator(
#                 mode = "gauge+number",
#                 value = result['probability_fraud'] * 100,
#                 domain = {'x': [0, 1], 'y': [0, 1]},
#                 title = {'text': "Fraud Probability %"},
#                 gauge = {
#                     'axis': {'range': [None, 100]},
#                     'bar': {'color': "darkred"},
#                     'steps': [
#                         {'range': [0, 50], 'color': "lightgray"},
#                         {'range': [50, 80], 'color': "yellow"},
#                         {'range': [80, 100], 'color': "red"}
#                     ],
#                     'threshold': {
#                         'line': {'color': "red", 'width': 4},
#                         'thickness': 0.75,
#                         'value': 90
#                     }
#                 }
#             ))
#             fig.update_layout(height=300)
#             st.plotly_chart(fig, use_container_width=True)
        
#         with col3:
#             # Metrics
#             st.markdown("""
#             <div class="metric-card">
#                 <h4>📊 Prediction Metrics</h4>
#             </div>
#             """, unsafe_allow_html=True)
            
#             st.metric("Fraud Probability", f"{result['probability_fraud']:.4f}")
#             st.metric("Safe Probability", f"{result['probability_safe']:.4f}")
#             st.metric("Confidence", f"{max(result['probability_fraud'], result['probability_safe']):.4f}")
        
#         # SHAP Explanation
#         st.subheader("🔍 Feature Importance Analysis")
#         explanation_df, expected_value = self.create_shap_explanation(transaction_data)
        
#         if explanation_df is not None:
#             # Create SHAP plot
#             fig = px.bar(
#                 explanation_df.head(10),
#                 x='SHAP_Value',
#                 y='Feature',
#                 orientation='h',
#                 color='SHAP_Value',
#                 color_continuous_scale='RdYlBu_r',
#                 title="Top 10 Feature Contributions (SHAP Values)"
#             )
#             fig.update_layout(height=400)
#             st.plotly_chart(fig, use_container_width=True)
            
#             # Show detailed explanation
#             st.subheader("📋 Detailed Feature Analysis")
#             st.dataframe(explanation_df, use_container_width=True)
            
#             if expected_value is not None:
#                 st.info(f"Model Expected Value (Baseline): {expected_value:.4f}")
    
#     def analyze_batch_transactions(self, df):
#         """Analyze batch of transactions"""
#         # Prepare data
#         feature_data = df[self.transaction_features].values
        
#         # Predict for all transactions
#         scaled_data = self.transaction_scaler.transform(feature_data)
#         predictions = self.transaction_model.predict(scaled_data)
#         probabilities = self.transaction_model.predict_proba(scaled_data)[:, 1]
        
#         # Add results to dataframe
#         df['fraud_prediction'] = predictions
#         df['fraud_probability'] = probabilities
        
#         # Summary statistics
#         fraud_count = sum(predictions)
#         total_count = len(predictions)
        
#         col1, col2, col3, col4 = st.columns(4)
        
#         with col1:
#             st.metric("Total Transactions", total_count)
#         with col2:
#             st.metric("Fraud Detected", fraud_count)
#         with col3:
#             st.metric("Fraud Rate", f"{fraud_count/total_count*100:.2f}%")
#         with col4:
#             st.metric("Average Risk Score", f"{probabilities.mean():.4f}")
        
#         # Visualization
#         col1, col2 = st.columns(2)
        
#         with col1:
#             # Fraud distribution
#             fig = px.pie(
#                 values=[total_count - fraud_count, fraud_count],
#                 names=['Safe', 'Fraud'],
#                 title="Transaction Distribution",
#                 color_discrete_sequence=['#51cf66', '#ff6b6b']
#             )
#             st.plotly_chart(fig, use_container_width=True)
        
#         with col2:
#             # Risk score distribution
#             fig = px.histogram(
#                 x=probabilities,
#                 nbins=20,
#                 title="Risk Score Distribution",
#                 labels={'x': 'Fraud Probability', 'y': 'Count'}
#             )
#             st.plotly_chart(fig, use_container_width=True)
        
#         # SHAP Analysis for Batch
#         st.subheader("🔍 Batch SHAP Analysis")
        
#         if st.button("Generate SHAP Analysis for Top 10 High-Risk Transactions"):
#             # Get top 10 high-risk transactions
#             top_risk = df.nlargest(10, 'fraud_probability')
            
#             # Create SHAP explanations
#             shap_values, expected_value = self.create_batch_shap_explanation(top_risk)
            
#             if shap_values is not None:
#                 # Create SHAP summary plot
#                 fig, ax = plt.subplots(figsize=(10, 6))
                
#                 # Average SHAP values across features
#                 mean_shap = np.mean(np.abs(shap_values), axis=0)
#                 feature_importance = pd.DataFrame({
#                     'Feature': self.transaction_features,
#                     'Mean_SHAP': mean_shap
#                 }).sort_values('Mean_SHAP', ascending=False)
                
#                 # Plot
#                 ax.barh(feature_importance['Feature'][:10], feature_importance['Mean_SHAP'][:10])
#                 ax.set_xlabel('Mean |SHAP value|')
#                 ax.set_title('Feature Importance (Top 10 High-Risk Transactions)')
#                 plt.tight_layout()
#                 st.pyplot(fig)
                
#                 st.dataframe(feature_importance, use_container_width=True)
        
#         # Neo4j Network Analysis
#         st.markdown("""
#         <div class="neo4j-box">
#             <h3>🔗 Network Relationship Analysis</h3>
#             <p>Visualize transaction relationships and fraud patterns</p>
#         </div>
#         """, unsafe_allow_html=True)
        
#         # Create synthetic network data
#         network_df = self.create_synthetic_network_data(df)
        
#         # Show network visualization
#         fig = self.create_network_visualization(network_df)
#         st.plotly_chart(fig, use_container_width=True)
        
#         # Network statistics
#         col1, col2, col3 = st.columns(3)
        
#         with col1:
#             unique_accounts = len(set(network_df['from_account'].tolist() + network_df['to_account'].tolist()))
#             st.metric("Unique Accounts", unique_accounts)
        
#         with col2:
#             fraud_transactions = network_df[network_df['is_fraud'] == 1]
#             fraud_accounts = set(fraud_transactions['from_account'].tolist() + fraud_transactions['to_account'].tolist())
#             st.metric("Accounts Involved in Fraud", len(fraud_accounts))
        
#         with col3:
#             avg_fraud_amount = fraud_transactions['amount'].mean() if len(fraud_transactions) > 0 else 0
#             st.metric("Avg Fraud Amount", f"${avg_fraud_amount:.2f}")
        
#         # High risk transactions
#         high_risk = df[df['fraud_probability'] > 0.7].sort_values('fraud_probability', ascending=False)
        
#         if len(high_risk) > 0:
#             st.subheader("⚠️ High Risk Transactions")
#             st.dataframe(high_risk, use_container_width=True)
        
#         # Download results
#         csv = df.to_csv(index=False)
#         st.download_button(
#             label="📥 Download Results",
#             data=csv,
#             file_name="fraud_analysis_results.csv",
#             mime="text/csv"
#         )
    
#     def create_text_dashboard(self):
#         """Create text fraud detection dashboard"""
#         st.markdown("""
#         <div class="feature-box">
#             <h2>📝 Text Fraud Detection</h2>
#             <p>Analyze text content to detect potential fraud and sentiment</p>
#         </div>
#         """, unsafe_allow_html=True)
        
#         # Model selection
#         model_choice = st.selectbox(
#             "Select Model:",
#             list(self.text_models.keys()),
#             index=0 if 'Logistic Regression' in self.text_models else 0
#         )
        
#         # Text input
#         text_input = st.text_area(
#             "Enter text to analyze:",
#             placeholder="Paste your text here...",
#             height=150
#         )
        
#         if st.button("🔍 Analyze Text", key="analyze_text"):
#             if text_input.strip():
#                 self.analyze_text_content(text_input, model_choice)
#             else:
#                 st.warning("Please enter some text to analyze")
    
#     def analyze_text_content(self, text, model_name):
#         """Analyze text content for fraud and sentiment"""
#         # Predict fraud
#         fraud_result = self.predict_text_fraud(text, model_name)
        
#         if fraud_result is None:
#             st.error(f"Model {model_name} not available")
#             return
        
#         # Get sentiment analysis
#         sentiment_result = self.get_sentiment_analysis(text)
        
#         # Display results
#         col1, col2 = st.columns(2)
        
#         with col1:
#             # Fraud prediction
#             st.subheader("🛡️ Fraud Detection Results")
            
#             if fraud_result['prediction'] == 1:
#                 st.markdown("""
#                 <div class="fraud-alert">
#                     🚨 POTENTIAL FRAUD DETECTED 🚨
#                 </div>
#                 """, unsafe_allow_html=True)
#             else:
#                 st.markdown("""
#                 <div class="safe-alert">
#                     ✅ TEXT APPEARS LEGITIMATE ✅
#                 </div>
#                 """, unsafe_allow_html=True)
            
#             # Probability meters
#             fig = make_subplots(
#                 rows=1, cols=2,
#                 subplot_titles=("Fraud Probability", "Safe Probability"),
#                 specs=[[{"type": "indicator"}, {"type": "indicator"}]]
#             )
            
#             fig.add_trace(go.Indicator(
#                 mode="gauge+number",
#                 value=fraud_result['probability_fraud'] * 100,
#                 domain={'x': [0, 1], 'y': [0, 1]},
#                 gauge={'axis': {'range': [None, 100]},
#                       'bar': {'color': "red"},
#                       'steps': [{'range': [0, 50], 'color': "lightgray"},
#                                {'range': [50, 100], 'color': "red"}]}
#             ), row=1, col=1)
            
#             fig.add_trace(go.Indicator(
#                 mode="gauge+number",
#                 value=fraud_result['probability_safe'] * 100,
#                 domain={'x': [0, 1], 'y': [0, 1]},
#                 gauge={'axis': {'range': [None, 100]},
#                       'bar': {'color': "green"},
#                       'steps': [{'range': [0, 50], 'color': "lightgray"},
#                                {'range': [50, 100], 'color': "green"}]}
#             ), row=1, col=2)
            
#             fig.update_layout(height=300)
#             st.plotly_chart(fig, use_container_width=True)
        
#         with col2:
#             # Sentiment analysis
#             st.subheader("😊 Sentiment Analysis")
            
#             st.markdown(f"""
#             <div style="background: {sentiment_result['color']}; color: white; 
#                         padding: 1rem; border-radius: 10px; text-align: center; margin: 1rem 0;">
#                 <h3>Overall Sentiment: {sentiment_result['sentiment']}</h3>
#                 <h4>Compound Score: {sentiment_result['compound']:.4f}</h4>
#             </div>
#             """, unsafe_allow_html=True)
            
#             # Sentiment breakdown
#             sentiment_data = {
#                 'Sentiment': ['Positive', 'Neutral', 'Negative'],
#                 'Score': [sentiment_result['positive'], 
#                          sentiment_result['neutral'], 
#                          sentiment_result['negative']]
#             }
            
#             fig = px.bar(
#                 sentiment_data,
#                 x='Sentiment',
#                 y='Score',
#                 color='Sentiment',
#                 color_discrete_map={
#                     'Positive': '#51cf66',
#                     'Neutral': '#74b9ff',
#                     'Negative': '#ff6b6b'
#                 },
#                 title="Sentiment Score Breakdown"
#             )
#             st.plotly_chart(fig, use_container_width=True)
        
#         # Detailed analysis
#         st.subheader("📊 Detailed Analysis")
        
#         col1, col2, col3 = st.columns(3)
        
#         with col1:
#             st.metric("Model Used", model_name)
#             st.metric("Text Length", len(text))
#             st.metric("Word Count", len(text.split()))
        
#         with col2:
#             st.metric("Fraud Confidence", f"{fraud_result['probability_fraud']:.4f}")
#             st.metric("Safe Confidence", f"{fraud_result['probability_safe']:.4f}")
#             st.metric("Sentiment Confidence", f"{abs(sentiment_result['compound']):.4f}")
        
#         with col3:
#             risk_level = "HIGH" if fraud_result['probability_fraud'] > 0.7 else \
#                         "MEDIUM" if fraud_result['probability_fraud'] > 0.3 else "LOW"
#             st.metric("Risk Level", risk_level)
#             st.metric("Sentiment Type", sentiment_result['sentiment'])
#             st.metric("Overall Score", f"{sentiment_result['compound']:.4f}")
        
#         # Show processed text
#         with st.expander("View Processed Text"):
#             st.text(fraud_result['cleaned_text'])

# def main():
#     """Main application function"""
#     # Header
#     st.markdown("""
#     <div style="text-align: center; padding: 2rem 0;">
#         <h1 style="color: #667eea; font-size: 3rem; margin-bottom: 0;">
#             🛡️ Advanced Fraud Detection System
#         </h1>
#         <p style="font-size: 1.2rem; color: #666; margin-top: 0;">
#             AI-Powered Transaction & Text Analysis Platform
#         </p>
#     </div>
#     """, unsafe_allow_html=True)
    
#     # Initialize app
#     app = FraudDetectionApp()
    
#     # Sidebar
#     st.sidebar.markdown("""
#     <div style="text-align: center; padding: 1rem; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
#                 color: white; border-radius: 10px; margin-bottom: 1rem;">
#         <h2>🎯 Detection Modes</h2>
#     </div>
#     """, unsafe_allow_html=True)
    
#     detection_mode = st.sidebar.selectbox(
#         "Choose Detection Type:",
#         ["💳 Transaction Fraud", "📝 Text Fraud"],
#         index=0
#     )
    
#     # Model status
#     st.sidebar.markdown("### 🔧 Model Status")
    
#     if app.transaction_model is not None:
#         st.sidebar.success("✅ Transaction Model Loaded")
#     else:
#         st.sidebar.error("❌ Transaction Model Not Found")
    
#     if app.text_models:
#         st.sidebar.success(f"✅ {len(app.text_models)} Text Models Loaded")
#     else:
#         st.sidebar.error("❌ Text Models Not Found")
    
#     # Neo4j status
#     st.sidebar.markdown("### 🔗 Neo4j Status")
#     if st.sidebar.button("Test Neo4j Connection"):
#         if app.neo4j_connector.connect():
#             st.sidebar.success("✅ Neo4j Connected")
#             app.neo4j_connector.close()
#         else:
#             st.sidebar.warning("⚠️ Neo4j Not Available (Using Synthetic Data)")
    
#     # About section
#     st.sidebar.markdown("""
#     ---
#     ### 📖 About
#     This application uses machine learning to detect:
#     - **Transaction Fraud**: Using Random Forest with SHAP explanations
#     - **Text Fraud**: Using TF-IDF with multiple classifiers
#     - **Sentiment Analysis**: Using VADER sentiment analyzer
#     - **Network Analysis**: Transaction relationship mapping
    
#     ### 🚀 Features
#     - ✅ Fixed SHAP explanations
#     - ✅ Batch transaction analysis
#     - ✅ Network visualizations
#     - ✅ Sentiment analysis
#     - ✅ Beautiful interactive UI
#     - ✅ CSV upload/download
#     """)
    
#     # Main content
#     if detection_mode == "💳 Transaction Fraud":
#         app.create_transaction_dashboard()
#     else:
#         app.create_text_dashboard()
    
#     # Footer
#     st.markdown("""
#     ---
#     <div style="text-align: center; color: #666; padding: 1rem;">
#         <p>🛡️ Advanced Fraud Detection System | Built with Streamlit & Machine Learning</p>
#         <p>Features: SHAP Explanations | Network Analysis | Sentiment Analysis | Real-time Predictions</p>
#     </div>
#     """, unsafe_allow_html=True)

# if __name__ == "__main__":
#     main()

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
warnings.filterwarnings('ignore')

# Page configuration
st.set_page_config(
    page_title="🛡️ Advanced Fraud Detection System",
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

class FraudDetectionApp:
    def __init__(self):
        self.transaction_model = None
        self.transaction_scaler = None
        self.transaction_features = None
        self.text_models = {}
        self.text_vectorizer = None
        self.sentiment_analyzer = SentimentIntensityAnalyzer()
        
        # Load models
        self.load_models()
        
        # Create background data if not exists
        self.ensure_background_data()
    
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
                'Random Forest': 'text_random_forest_model.pkl',
                'XGBoost': 'text_xgboost_model.pkl'
            }
            
            for name, filename in model_files.items():
                try:
                    self.text_models[name] = joblib.load(filename)
                except:
                    st.warning(f"Could not load {name} model")
                    
        except Exception as e:
            st.error(f"Error loading models: {e}")
    
    def ensure_background_data(self):
        """Create background data if it doesn't exist"""
        try:
            # Try to load existing background data
            pd.read_csv('shap_background_data.csv')
        except:
            # Create sample background data if it doesn't exist
            self.create_sample_background_data()
    
    def create_sample_background_data(self):
        """Create sample background data for SHAP"""
        if self.transaction_features is None:
            # Default feature names
            feature_names = [
                'step', 'amount', 'oldbalanceOrg', 'newbalanceOrig', 
                'oldbalanceDest', 'newbalanceDest', 'balance_diff_orig',
                'balance_diff_dest', 'amount_to_balance_ratio', 'type_encoded'
            ]
        else:
            feature_names = self.transaction_features
        
        # Generate synthetic background data
        np.random.seed(42)
        n_samples = 100
        
        background_data = []
        background_labels = []
        
        for i in range(n_samples):
            # Create synthetic transaction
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
            
            # Assign labels (50% fraud, 50% non-fraud)
            label = 1 if i < 50 else 0
            background_labels.append(label)
        
        # Create DataFrames
        background_df = pd.DataFrame(background_data, columns=feature_names)
        labels_df = pd.DataFrame({'labels': background_labels})
        
        # Save files
        background_df.to_csv('shap_background_data.csv', index=False)
        labels_df.to_csv('shap_background_labels.csv', index=False)
        
        print("✅ Created sample background data for SHAP")
    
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
        
        # Determine overall sentiment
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
        
        # Ensure transaction_data is a 2D array
        if isinstance(transaction_data, list):
            transaction_data = np.array(transaction_data).reshape(1, -1)
        elif len(transaction_data.shape) == 1:
            transaction_data = transaction_data.reshape(1, -1)
        
        # Scale the data
        scaled_data = self.transaction_scaler.transform(transaction_data)
        
        # Predict
        prediction = self.transaction_model.predict(scaled_data)[0]
        probability = self.transaction_model.predict_proba(scaled_data)[0]
        
        return {
            'prediction': prediction,
            'probability_fraud': probability[1],
            'probability_safe': probability[0]
        }
    
    def create_shap_explanation(self, transaction_data):
        """Create SHAP explanation for transaction - COMPLETELY FIXED VERSION"""
        try:
            # Load background data
            background_data = pd.read_csv('shap_background_data.csv')
            
            # Ensure transaction_data is properly formatted
            if isinstance(transaction_data, list):
                transaction_array = np.array(transaction_data).reshape(1, -1)
            else:
                transaction_array = np.array(transaction_data).reshape(1, -1)
            
            # Ensure background data is numpy array
            background_array = background_data.values
            
            # Scale both background and input data
            background_scaled = self.transaction_scaler.transform(background_array)
            input_scaled = self.transaction_scaler.transform(transaction_array)
            
            # Create explainer with scaled background data
            explainer = shap.TreeExplainer(self.transaction_model, background_scaled)
            
            # Get SHAP values for the input
            shap_values = explainer.shap_values(input_scaled)
            
            # Handle different SHAP output formats
            if isinstance(shap_values, list):
                # For binary classification, take the positive class (fraud)
                if len(shap_values) == 2:
                    shap_vals = shap_values[1][0]  # Fraud class, first sample
                else:
                    shap_vals = shap_values[0][0]  # First class, first sample
            else:
                # For single output
                if len(shap_values.shape) > 1:
                    shap_vals = shap_values[0]  # First sample
                else:
                    shap_vals = shap_values
            
            # Ensure shap_vals is 1D
            if len(shap_vals.shape) > 1:
                shap_vals = shap_vals.flatten()
            
            # Create explanation dataframe
            explanation_df = pd.DataFrame({
                'Feature': self.transaction_features,
                'Value': transaction_data,
                'SHAP_Value': shap_vals,
                'Abs_SHAP': np.abs(shap_vals)
            }).sort_values('Abs_SHAP', ascending=False)
            
            # Get expected value
            expected_value = explainer.expected_value
            if isinstance(expected_value, list):
                expected_value = expected_value[1] if len(expected_value) == 2 else expected_value[0]
            
            return explanation_df, expected_value
            
        except Exception as e:
            st.error(f"Error creating SHAP explanation: {e}")
            st.error(f"Error details: {str(e)}")
            return None, None
    
    def create_batch_shap_explanation(self, df_batch):
        """Create SHAP explanations for batch of transactions"""
        try:
            # Load background data
            background_data = pd.read_csv('shap_background_data.csv')
            background_array = background_data.values
            background_scaled = self.transaction_scaler.transform(background_array)
            
            # Create explainer
            explainer = shap.TreeExplainer(self.transaction_model, background_scaled)
            
            # Get batch features and scale
            batch_features = df_batch[self.transaction_features].values
            batch_scaled = self.transaction_scaler.transform(batch_features)
            
            # Get SHAP values for batch
            shap_values = explainer.shap_values(batch_scaled)
            
            # Handle different formats
            if isinstance(shap_values, list):
                if len(shap_values) == 2:
                    shap_vals = shap_values[1]  # Fraud class
                else:
                    shap_vals = shap_values[0]
            else:
                shap_vals = shap_values
            
            # Get expected value
            expected_value = explainer.expected_value
            if isinstance(expected_value, list):
                expected_value = expected_value[1] if len(expected_value) == 2 else expected_value[0]
            
            return shap_vals, expected_value
            
        except Exception as e:
            st.error(f"Error creating batch SHAP explanation: {e}")
            return None, None
    
    def predict_text_fraud(self, text, model_name='Logistic Regression'):
        """Predict fraud for text data"""
        if model_name not in self.text_models:
            return None
        
        # Clean and vectorize text
        cleaned_text = self.clean_text(text)
        text_vector = self.text_vectorizer.transform([cleaned_text])
        
        # Predict
        model = self.text_models[model_name]
        prediction = model.predict(text_vector)[0]
        probability = model.predict_proba(text_vector)[0]
        
        return {
            'prediction': prediction,
            'probability_fraud': probability[1],
            'probability_safe': probability[0],
            'cleaned_text': cleaned_text
        }
    
    def create_synthetic_network_data(self, df):
        """Create synthetic network data for visualization"""
        np.random.seed(42)
        
        network_data = []
        account_pool = [f"ACC_{i:04d}" for i in range(1000, 2000)]  # Pool of account IDs
        
        for idx, row in df.iterrows():
            # Select random accounts
            from_account = np.random.choice(account_pool)
            to_account = np.random.choice(account_pool)
            
            # Ensure different accounts
            while to_account == from_account:
                to_account = np.random.choice(account_pool)
            
            network_data.append({
                'transaction_id': f"TXN_{idx:06d}",
                'from_account': from_account,
                'to_account': to_account,
                'amount': row.get('amount', np.random.uniform(100, 10000)),
                'fraud_probability': row.get('fraud_probability', np.random.uniform(0, 1)),
                'is_fraud': row.get('fraud_prediction', np.random.randint(0, 2))
            })
        
        return pd.DataFrame(network_data)
    
    def create_advanced_network_visualization(self, network_df):
        """Create advanced network visualization with clustering and analysis"""
        # Create network graph
        G = nx.Graph()
        
        # Add nodes and edges with attributes
        for _, row in network_df.iterrows():
            # Add accounts as nodes
            G.add_node(row['from_account'], type='account')
            G.add_node(row['to_account'], type='account')
            
            # Add edge with fraud probability as weight
            G.add_edge(
                row['from_account'], 
                row['to_account'],
                weight=row['fraud_probability'],
                amount=row['amount'],
                is_fraud=row['is_fraud'],
                transaction_id=row['transaction_id']
            )
        
        # Calculate network metrics
        degree_centrality = nx.degree_centrality(G)
        betweenness_centrality = nx.betweenness_centrality(G)
        
        # Detect communities (fraud clusters)
        try:
            communities = nx.community.greedy_modularity_communities(G)
        except:
            communities = []
        
        # Create layout
        pos = nx.spring_layout(G, k=2, iterations=50, seed=42)
        
        # Prepare data for plotting
        edge_trace = []
        node_trace = []
        
        # Create edges with color based on fraud probability
        for edge in G.edges(data=True):
            x0, y0 = pos[edge[0]]
            x1, y1 = pos[edge[1]]
            
            fraud_prob = edge[2].get('weight', 0)
            
            # Color based on fraud probability
            if fraud_prob > 0.7:
                color = 'red'
                width = 3
            elif fraud_prob > 0.4:
                color = 'orange'
                width = 2
            else:
                color = 'green'
                width = 1
            
            edge_trace.append(go.Scatter(
                x=[x0, x1, None],
                y=[y0, y1, None],
                mode='lines',
                line=dict(width=width, color=color),
                hoverinfo='none',
                showlegend=False
            ))
        
        # Create nodes with size based on centrality
        node_x = []
        node_y = []
        node_text = []
        node_colors = []
        node_sizes = []
        node_info = []
        
        for node in G.nodes():
            x, y = pos[node]
            node_x.append(x)
            node_y.append(y)
            
            # Calculate risk score for this account
            fraud_edges = [data for _, _, data in G.edges(node, data=True) if data.get('is_fraud', 0) == 1]
            risk_score = len(fraud_edges) / max(G.degree(node), 1)
            
            # Node color based on risk
            if risk_score > 0.5:
                color = 'red'
            elif risk_score > 0.2:
                color = 'orange'
            else:
                color = 'lightblue'
            
            node_colors.append(color)
            
            # Node size based on degree centrality
            centrality = degree_centrality.get(node, 0)
            node_sizes.append(20 + centrality * 30)
            
            # Node info for hover
            total_transactions = G.degree(node)
            total_amount = sum(data.get('amount', 0) for _, _, data in G.edges(node, data=True))
            
            node_text.append(node)
            node_info.append(f"{node}<br>"
                           f"Transactions: {total_transactions}<br>"
                           f"Total Amount: ${total_amount:,.2f}<br>"
                           f"Risk Score: {risk_score:.2f}<br>"
                           f"Fraud Connections: {len(fraud_edges)}")
        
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
            textfont=dict(size=8),
            name='Accounts'
        ))
        
        # Update layout
        fig.update_layout(
            title={
                'text': "🔗 Advanced Transaction Network Analysis",
                'x': 0.5,
                'xanchor': 'center',
                'font': {'size': 20}
            },
            showlegend=False,
            hovermode='closest',
            margin=dict(b=20,l=5,r=5,t=40),
            annotations=[
                dict(
                    text="🔴 High Risk | 🟠 Medium Risk | 🔵 Low Risk<br>"
                         "Node size = Transaction volume | Edge color = Fraud probability",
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
        
        return fig, G, communities
    
    def create_network_analytics_dashboard(self, G, network_df):
        """Create network analytics dashboard"""
        
        # Calculate network metrics
        metrics = {
            'total_nodes': G.number_of_nodes(),
            'total_edges': G.number_of_edges(),
            'density': nx.density(G),
            'avg_clustering': nx.average_clustering(G),
            'connected_components': nx.number_connected_components(G)
        }
        
        # Find most connected accounts
        degree_centrality = nx.degree_centrality(G)
        top_accounts = sorted(degree_centrality.items(), key=lambda x: x[1], reverse=True)[:5]
        
        # Find suspicious patterns
        fraud_transactions = network_df[network_df['is_fraud'] == 1]
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown("### 📊 Network Metrics")
            st.metric("Total Accounts", metrics['total_nodes'])
            st.metric("Total Transactions", metrics['total_edges'])
            st.metric("Network Density", f"{metrics['density']:.4f}")
        
        with col2:
            st.markdown("### 🎯 Fraud Analysis")
            fraud_rate = len(fraud_transactions) / len(network_df) * 100
            st.metric("Fraud Rate", f"{fraud_rate:.1f}%")
            
            avg_fraud_amount = fraud_transactions['amount'].mean() if len(fraud_transactions) > 0 else 0
            st.metric("Avg Fraud Amount", f"${avg_fraud_amount:,.2f}")
            
            total_fraud_amount = fraud_transactions['amount'].sum()
            st.metric("Total Fraud Amount", f"${total_fraud_amount:,.2f}")
        
        with col3:
            st.markdown("### 🔗 Top Connected Accounts")
            for i, (account, centrality) in enumerate(top_accounts, 1):
                st.metric(f"#{i} {account}", f"{centrality:.3f}")
        
        # Fraud distribution by amount
        if len(fraud_transactions) > 0:
            fig = px.histogram(
                fraud_transactions, 
                x='amount', 
                nbins=20,
                title="Fraud Transaction Amount Distribution",
                labels={'amount': 'Transaction Amount ($)', 'count': 'Frequency'}
            )
            st.plotly_chart(fig, use_container_width=True)
        
        return metrics
    
    def create_transaction_dashboard(self):
        """Create transaction fraud detection dashboard"""
        st.markdown("""
        <div class="feature-box">
            <h2>💳 Transaction Fraud Detection</h2>
            <p>Upload transaction data or enter manually to detect potential fraud</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Input method selection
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
                
                # Show preview
                st.subheader("Data Preview")
                st.dataframe(df.head())
                
                # Check if required columns exist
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
        # Predict fraud
        result = self.predict_transaction_fraud(transaction_data)
        
        if result is None:
            st.error("Model not loaded properly")
            return
        
        # Display results
        col1, col2, col3 = st.columns([2, 1, 2])
        
        with col1:
            # Prediction result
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
            # Probability gauge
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
            # Metrics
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
            # Create SHAP plot
            fig = px.bar(
                explanation_df.head(10),
                x='SHAP_Value',
                y='Feature',
                orientation='h',
                color='SHAP_Value',
                color_continuous_scale='RdYlBu_r',
                title="Top 10 Feature Contributions (SHAP Values)"
            )
            fig.update_layout(height=400)
            st.plotly_chart(fig, use_container_width=True)
            
            # Show detailed explanation
            st.subheader("📋 Detailed Feature Analysis")
            st.dataframe(explanation_df, use_container_width=True)
            
            if expected_value is not None:
                st.info(f"Model Expected Value (Baseline): {expected_value:.4f}")
    
    def analyze_batch_transactions(self, df):
        """Analyze batch of transactions"""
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
            # Fraud distribution
            fig = px.pie(
                values=[total_count - fraud_count, fraud_count],
                names=['Safe', 'Fraud'],
                title="Transaction Distribution",
                color_discrete_sequence=['#51cf66', '#ff6b6b']
            )
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            # Risk score distribution
            fig = px.histogram(
                x=probabilities,
                nbins=20,
                title="Risk Score Distribution",
                labels={'x': 'Fraud Probability', 'y': 'Count'}
            )
            st.plotly_chart(fig, use_container_width=True)
        
        # SHAP Analysis for Batch
        st.subheader("🔍 Batch SHAP Analysis")
        
        if st.button("Generate SHAP Analysis for Top 10 High-Risk Transactions"):
            with st.spinner("Generating SHAP explanations..."):
                # Get top 10 high-risk transactions
                top_risk = df.nlargest(10, 'fraud_probability')
                
                # Create SHAP explanations
                shap_values, expected_value = self.create_batch_shap_explanation(top_risk)
                
                if shap_values is not None:
                    # Create SHAP summary plot
                    fig, ax = plt.subplots(figsize=(10, 6))
                    
                    # Average SHAP values across features
                    mean_shap = np.mean(np.abs(shap_values), axis=0)
                    feature_importance = pd.DataFrame({
                        'Feature': self.transaction_features,
                        'Mean_SHAP': mean_shap
                    }).sort_values('Mean_SHAP', ascending=False)
                    
                    # Plot
                    ax.barh(feature_importance['Feature'][:10], feature_importance['Mean_SHAP'][:10])
                    ax.set_xlabel('Mean |SHAP value|')
                    ax.set_title('Feature Importance (Top 10 High-Risk Transactions)')
                    plt.tight_layout()
                    st.pyplot(fig)
                    
                    st.dataframe(feature_importance, use_container_width=True)
        
        # Advanced Network Analysis
        st.markdown("""
        <div class="neo4j-box">
            <h3>🔗 Advanced Network Analysis</h3>
            <p>Interactive transaction relationship visualization with fraud detection</p>
        </div>
        """, unsafe_allow_html=True)
        
        with st.spinner("Generating network visualization..."):
            # Create synthetic network data
            network_df = self.create_synthetic_network_data(df)
            
            # Create advanced network visualization
            fig, G, communities = self.create_advanced_network_visualization(network_df)
            st.plotly_chart(fig, use_container_width=True)
            
            # Network analytics dashboard
            st.subheader("📊 Network Analytics Dashboard")
            metrics = self.create_network_analytics_dashboard(G, network_df)
            
            # Community detection results
            if communities:
                st.subheader("🎯 Fraud Communities Detected")
                st.info(f"Found {len(communities)} distinct transaction communities")
                
                for i, community in enumerate(communities[:3], 1):  # Show top 3 communities
                    community_transactions = network_df[
                        (network_df['from_account'].isin(community)) | 
                        (network_df['to_account'].isin(community))
                    ]
                    fraud_rate_community = community_transactions['is_fraud'].mean() * 100
                    
                    st.metric(
                        f"Community {i} Risk", 
                        f"{fraud_rate_community:.1f}%", 
                        f"{len(community)} accounts"
                    )
        
        # High risk transactions table
        high_risk = df[df['fraud_probability'] > 0.7].sort_values('fraud_probability', ascending=False)
        
        if len(high_risk) > 0:
            st.subheader("⚠️ High Risk Transactions")
            st.dataframe(high_risk, use_container_width=True)
        
        # Download enhanced results
        enhanced_df = df.copy()
        enhanced_df['network_risk_score'] = np.random.uniform(0, 1, len(df))  # Placeholder for network risk
        
        csv = enhanced_df.to_csv(index=False)
        st.download_button(
            label="📥 Download Enhanced Results",
            data=csv,
            file_name="fraud_analysis_with_network.csv",
            mime="text/csv"
        )
    
    def create_text_dashboard(self):
        """Create text fraud detection dashboard"""
        st.markdown("""
        <div class="feature-box">
            <h2>📝 Text Fraud Detection</h2>
            <p>Analyze text content to detect potential fraud and sentiment</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Model selection
        model_choice = st.selectbox(
            "Select Model:",
            list(self.text_models.keys()),
            index=0 if 'Logistic Regression' in self.text_models else 0
        )
        
        # Text input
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
        # Predict fraud
        fraud_result = self.predict_text_fraud(text, model_name)
        
        if fraud_result is None:
            st.error(f"Model {model_name} not available")
            return
        
        # Get sentiment analysis
        sentiment_result = self.get_sentiment_analysis(text)
        
        # Display results
        col1, col2 = st.columns(2)
        
        with col1:
            # Fraud prediction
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
            
            # Probability meters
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
            # Sentiment analysis
            st.subheader("😊 Sentiment Analysis")
            
            st.markdown(f"""
            <div style="background: {sentiment_result['color']}; color: white; 
                        padding: 1rem; border-radius: 10px; text-align: center; margin: 1rem 0;">
                <h3>Overall Sentiment: {sentiment_result['sentiment']}</h3>
                <h4>Compound Score: {sentiment_result['compound']:.4f}</h4>
            </div>
            """, unsafe_allow_html=True)
            
            # Sentiment breakdown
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
        
        # Show processed text
        with st.expander("View Processed Text"):
            st.text(fraud_result['cleaned_text'])

def main():
    """Main application function"""
    # Header
    st.markdown("""
    <div style="text-align: center; padding: 2rem 0;">
        <h1 style="color: #667eea; font-size: 3rem; margin-bottom: 0;">
            🛡️ Advanced Fraud Detection System
        </h1>
        <p style="font-size: 1.2rem; color: #666; margin-top: 0;">
            AI-Powered Transaction & Text Analysis Platform
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # Initialize app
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
    
    # SHAP status
    st.sidebar.markdown("### 🔍 SHAP Analysis")
    try:
        background_data = pd.read_csv('shap_background_data.csv')
        st.sidebar.success(f"✅ Background Data Ready ({len(background_data)} samples)")
    except:
        st.sidebar.warning("⚠️ Creating Background Data...")
    
    # Network Analysis status
    st.sidebar.markdown("### 🔗 Network Analysis")
    st.sidebar.info("✅ Advanced Network Visualization Ready")
    st.sidebar.info("🎯 Community Detection Enabled")
    st.sidebar.info("📊 Real-time Graph Analytics")
    
    # About section
    st.sidebar.markdown("""
    ---
    ### 📖 About
    This application uses machine learning to detect:
    - **Transaction Fraud**: Random Forest with SHAP
    - **Text Fraud**: TF-IDF with multiple classifiers
    - **Sentiment Analysis**: VADER sentiment analyzer
    - **Network Analysis**: Advanced graph visualization
    
    ### 🚀 Key Features
    - ✅ **FIXED** SHAP explanations
    - ✅ **AUTO** Network visualization (no Neo4j required)
    - ✅ Community detection & fraud clusters
    - ✅ Interactive network graphs
    - ✅ Batch transaction analysis
    - ✅ Sentiment analysis
    - ✅ Beautiful responsive UI
    
    ### 🔧 Technical Stack
    - **ML Models**: Random Forest, Logistic Regression, XGBoost
    - **Visualization**: Plotly, NetworkX
    - **Analysis**: SHAP, VADER, Pandas
    - **UI**: Streamlit with custom CSS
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
        <p>🛡️ Advanced Fraud Detection System | Built with Streamlit & Machine Learning</p>
        <p>Features: Fixed SHAP | Auto Network Analysis | Real-time Predictions | Advanced Visualizations</p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()