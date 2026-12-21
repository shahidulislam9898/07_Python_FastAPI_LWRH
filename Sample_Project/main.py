from fastapi import FastAPI, Form
import uvicorn
from pydantic import BaseModel
#from fastapi.responses import FileResponse
#from fastapi import HTTPException
app = FastAPI()

class Person(BaseModel):
    name:str
    age:int
    city:str
    is_bangladesh:bool

@app.post("/json")
async def json( name:str=Form(), age:int=Form(), city:str=Form()):
    return {
        "name":name,
        "age": age,
        "city":city
    }









# @app.get("/")
# async def home():
#     return {"message": "Hello FastAPI from inside script"}
# @app.post("/create")
# async def CreateData():
#     return {"message": "Create Data "}
# @app.delete("/delete")
# async def DeleteData():
#     return {"message": "Delete Data "}
# @app.put("/edit")
# async def EditData():
#     return{"message": "Edit Data "}

# @app.get("/read")
# async def ReadData():
#     return{"message": "Read Data "}

# @app.get("/demo1")
# async def demo1():
#     return{"Get":"Demo1 Get Method"}

## returning response
# @app.get("/demo1")
# async def demo1():
#     return JSONResponse(
#         status_code=201,
#         content={
#             "api":"/demo1",
#             "method":"GET",
#             "name": "ki",
#             "learning": "python",
#         }
#     )
## Returning http exception
# @app.get("/demo1")
# async def demo1():
#     return HTTPException(
#         status_code=400,
#         detail="Problem HTTP Request"
#     )

## download request
# @app.get("/download")
# async def download_file():
#     return FileResponse(
#         path="DOC-20261213-WA0003.pdf",
#         filename= "Md_Shahidul_Islam_CV_With_Documents.pdf",
#         media_type="application/pdf"
#     )
#
# @app.post("/demo2")
# async def demo2():
#     return{"Post":"Demo2 Post Method"}
# @app.put("/demo3")
# async def demo3():
#     return{"Put":"Demo3 Put Method for full edit"}
#
# @app.patch("/demo4")
# async def demo4():
#     return{"Patch":"Demo4 Patch Method for partial edit"}
# @app.delete("/demo5")
# async def demo5():
#     return{"Delete":"Demo5 Delete Method"}

## run the project auto reload using play button of pycharm:
if __name__ == '__main__':
    uvicorn.run('main:app', host='127.0.0.1', port=8000, reload= True)
