from database import SessionLocal
from fastapi import APIRouter
import aiofiles

files_router = APIRouter()
session = SessionLocal()


@files_router.get("/read_file")
def read_file():
      # To read whole file
      # with open ("files/readfile.txt", "r") as f:
      #       value = f.read()
      #       return value
      

      #To read line by line
      # with open("files/readfile.txt", "r") as f:
      #       for line in f:
      #             print(line.strip())

      #Read file and returns each line in a list
      with open("files/readfile.txt", "r") as f:
            lines = f.readlines()    
            return lines    


@files_router.get("/overwrite_file")
def overwrite_file():
      # "w" erases the existing content
      with open("files/readfile.txt", "w") as f:
            f.write("Hello there")

      with open("files/readfile.txt", "r") as f:
            return f.read()   


@files_router.get("/append_to_file")
def append_to_file():
      with open("files/readfile.txt", "a") as f:
            f.write("\nHow are you")

      with open("files/readfile.txt", "r") as f:
            return f.read()
      

#Other file operations
# Check file exists -> os.path.exists("sample.txt")
# Deleting a file -> os.remove("sample.txt")
# To handle filenotfound error -> except FileNotFoundError:

@files_router.get("/read_file_async")
async def read_file_async():
      async with aiofiles.open("files/readfile.txt", "r") as f:
            content = await f.read()
            return content
      

@files_router.get("/read_file_async_line_by_line")
async def read_file_async_line_by_line():
      async with aiofiles.open("files/readfile.txt", "r") as f:
            async for line in f:
                  print(line)


@files_router.get("/async_write_operation")
async def async_write_operation():
      async with aiofiles.open("files/readfile.txt", "w") as f:
            await f.write("Hello, the file has been overrided")

      async with aiofiles.open("files/readfile.txt", "r") as f:
            content = await f.read()

            return content
      
@files_router.get("/async_append_file")
async def async_append_file():
      async with aiofiles.open("files/readfile.txt", "a") as f:
            await f.write(" \nHello, Im thilak")

      async with aiofiles.open("files/readfile.txt", "r") as f:
            content = await f.read()

      return content      
      