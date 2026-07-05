# 1. Start with an official lightweight Python image
FROM python:3.12-slim

# 2. Create a folder named /app inside the container to work in
WORKDIR /app

# 3. Copy your ingredient list file from your computer into the container
COPY requirements.txt .

# 4. Tell Docker to install everything listed inside that requirements file
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copy the rest of your project code (like main.py) into the container
COPY . .

# 6. Open up port 8000 so we can access the web server later
EXPOSE 8000

# 7. The exact terminal command to turn on your FastAPI server inside the container
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]