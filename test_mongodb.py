from pymongo import MongoClient
uri = "mongodb+srv://shubhamdhaked2005_db_user:Admin123@cluster0.uqewp4u.mongodb.net/"
client = MongoClient(uri)
try:
    client.admin.command("ping")
    print("Connected successfully")
    client.close()

except Exception as e:
    raise Exception(
        "The following error occurred: ", e)