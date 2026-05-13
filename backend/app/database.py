from pymongo import MongoClient

MONGO_url = "mongodb+srv://chatbotaadmin:Basith2003@ai-chatbot-cluster.pr5tikm.mongodb.net/?appName=ai-chatbot-cluster"
client = MongoClient(MONGO_url)
db = client["ai_multi_model_chatbot"]
chat_collection = db["chat_history"]
print("mongodb connected successfully")