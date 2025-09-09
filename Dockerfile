# Step 1: Use an official Python base image
From python:3.10


# Step 2: Set the working directory inside the container
WORKDIR /app

# Step 3: Copy the dependency file and install them  (copy requirements.txt → /app)
COPY requirements.txt .
# --no-cache-dir tells pip don’t keep a local cache, reducing image size.
RUN pip install --no-cache-dir -r requirements.txt

# Step 4: Copy the rest of the application code  (copy everything in current dir → /app)
COPY . .                                                

# Step 5: Define command to run your FastAPI app
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "80"]