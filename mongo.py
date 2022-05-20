from pymongo import MongoClient

class MongoDBClient:
    def __init__(self, uri='mongodb://localhost:27017', database='test'):
        self.client = MongoClient(uri)
        self.db = self.client[database]
    
    def insert_one(self, collection, document):
        return self.db[collection].insert_one(document)
    
    def insert_many(self, collection, documents):
        return self.db[collection].insert_many(documents)
    
    def find(self, collection, query=None, limit=0):
        cursor = self.db[collection].find(query or {}, limit=limit)
        return list(cursor)
    
    def find_one(self, collection, query):
        return self.db[collection].find_one(query)
    
    def update_one(self, collection, query, update):
        return self.db[collection].update_one(query, update)
    
    def update_many(self, collection, query, update):
        return self.db[collection].update_many(query, update)
    
    def delete_one(self, collection, query):
        return self.db[collection].delete_one(query)
    
    def delete_many(self, collection, query):
        return self.db[collection].delete_many(query)
    
    def count(self, collection, query=None):
        return self.db[collection].count_documents(query or {})
    
    def close(self):
        self.client.close()
