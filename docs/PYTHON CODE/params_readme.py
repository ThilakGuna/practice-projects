from fastapi import Header
app = FastAPI()

# Query params example
# Query params are optional
# Query params are added with url after ? and splitted with &
# The function that receives the query param should contain the exact name in the function that is sent through url
# Example:
from fastapi import FastAPI

# Url:
"GET /items/?limit=5&search=phone"
#Int 10 in function is the default value
# 

@app.get("/items/")
def read_items(limit: int = 10, search: str | None = None):
    return {"limit": limit, "search": search}



#Path Params
#Path params are required since they are built with the url
#naming should be same when receiving the param in url and receving it in function

# Example:
# Url:
"http://localhost:8000/test_path_params/1"

@app.get("/items/{item_id}")
def read_item(item_id: int):
    return {"item_id": item_id}


#Header Params
#Used to access the params that comes through headers.

#Example:
#Header params
@app.get("/header_params")
def header_params(content_type: str | None = Header(None)):
    return content_type


