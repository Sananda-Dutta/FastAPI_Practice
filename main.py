from fastapi import FastAPI

# create a fastapi object 
app=FastAPI()

#Defining a route
@app.get("/")
#creating method 
def hello():
    return {"message": "Hello, Sananda!"}

#when we do uvicorn file_name:obj_name --reload
# the uvicorn server started behind the server 

#it means whenever someone hits url on the browser followed by the /users then it will show this response
@app.get("/users")
def get_users():
    return {"users": ["Alice", "Bob", "Charlie"]}