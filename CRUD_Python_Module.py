# Example Python Code to Insert a Document 

from pymongo import MongoClient 
from bson.objectid import ObjectId 

class AnimalShelter(object): 
    """ CRUD operations for Animal collection in MongoDB """ 

    def __init__(self, USER, PASS): 
        # Initializing the MongoClient. This helps to access the MongoDB 
        # databases and collections. This is hard-wired to use the aac 
        # database, the animals collection, and the aac user. 
        #  
        # 
        # Connection Variables 
        #  
        HOST = 'localhost' 
        PORT = 27017 
        DB = 'aac' 
        COL = 'animals' 
        # 
        # Initialize Connection 
        # 
        self.client = MongoClient('mongodb://%s:%s@%s:%d' % (USER,PASS,HOST,PORT)) 
        self.database = self.client['%s' % (DB)] 
        self.collection = self.database['%s' % (COL)] 

    # Create a method to return the next available record number for use in the create method
    
    # Complete this create method to implement the C in CRUD.
    # Add a parameter the dictionary or document that tells MongoDB what to insert
    # Add a try and except to handle errors
    # Use the collection and insertone to insert the document data
    # Accessing the returned object's property acknowledged to confirm if MongDB inserted the document
    # Catch the exception, store the error data in the variable e and print the error reason
    def create(self, data):
        if data is not None: 
            try:
                outcome = self.collection.insert_one(data)  # data should be dictionary
                return outcome.acknowledged
            except Exception as e:
                print(f"Documents Insertion to MongoDB Failed: {e}")
        return False 

    # Create method to implement the R in CRUD.
    # Add a parameter that tells MongoDB what to search for
    # Add a try and except to handle errors
    # Use the collection and find to search and store the results of the parameter to the matching documents
    # Store the cursor object into outcome
    # Converts all the matching doucments from cursor in to a list
    # Catch the exception, store the error data in the variable e and print the error reason
    # Print empty list
    def read(self, QueryData):
        if QueryData is not None: 
            try:
                outcome = self.collection.find(QueryData)  # data should be dictionary
                return list(outcome)
            except Exception as e:
                print(f"Documents Search and Return in MongoDB Failed: {e}")
        return []
    
    # Update method to implement the U in CRUD.
    # Takes query data (which documents to find) and NewValues (the fields to change).
    # Uses update_many with $set so only the given fields change.
    # Returns the number of documents modified, or 0 on failure.
    def update(self, QueryData, NewValues):
        if QueryData is not None and NewValues is not None:
            try:
                outcome = self.collection.update_many(QueryData, {"$set": NewValues})
                return outcome.modified_count
            except Exception as e:
                print(f"Documents Update in MongoDB Failed: {e}")
        return 0

    # Delete method to implement the D in CRUD.
    # Takes query data (which documents to remove).
    # Uses delete_many to remove every matching document.
    # Returns the number of documents removed, or 0 on failure.
    def delete(self, QueryData):
        if QueryData is not None:
            try:
                outcome = self.collection.delete_many(QueryData)
                return outcome.deleted_count
            except Exception as e:
                print(f"Documents Delete in MongoDB Failed: {e}")
        return 0