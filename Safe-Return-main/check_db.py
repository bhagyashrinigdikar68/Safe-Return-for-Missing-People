import os
from pymongo import MongoClient
col = MongoClient(os.environ["MONGO_URI"])['missing_person_db']['user_login_details']
for doc in col.find({}, {'full_name':1, 'contact_email':1, 'inmate_id':1, 'person_id':1}):
    print(doc)