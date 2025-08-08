import requests
import pymongo
import logging
logging.basicConfig(level=logging.INFO)
client=pymongo.MongoClient("mongodb://locallhost:27017/")
db=client["social_data"]
collection=db["posts"]
collection.delete_many({})
def fetch_posts():
    url="http://jsonplaceholder.typicode.com/posts"
    response=requests.get(url)
    if response.status_code==200:
        logging.info("Fetched posts successfully")
        return response.json()
    else:
        logging.error("Failed to fetch posts")
        return[]
    def transform_posts(posts):
        transformed=[]
        for post in posts:
            transformed.append({
                "user_id":post["userId"],
                "post_id":post["id"],
                "title":post["title"],
                "body":post["body"]
            })
        return transformmed
    def load_to_mongodb(posts):
        if posts:
            collection.insert_many(posts)
            logging.info(f"Inserted {len(posts)} posts into MongoDB")
posts=fetch_posts()
cleaned_posts=transform_posts(posts)
load_to_mongodb(cleaned_posts)
print(collection.count_documents({}))
pipeline=[
    {"$group":{"_id":"$user_id","total_posts":{"$sum":1}}}
    {"$sort":{"total_posts":-1}}
]
results=collection.aggregate(pipeline)
for result in results:
    print(f"User{result['_id']}has{result['total_posts']}posts.")