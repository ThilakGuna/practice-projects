FROM python:3.11-slim  
# Using python 3.11 version, slim is the type of the image
WORKDIR /app 
# Create a directory as /app inside the container


COPY requirements.txt .  
#Copy the requirements.txt into the /app
RUN pip install --no-cache-dir -r requirements.txt 
# Pip install inside the /app 

COPY . .  
#Copy all the files from the code to the /app

CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
# Default command when the container starts
# 0.0.0.0 allows access from outside the container
# 8000 exposed application port
