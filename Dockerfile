# Start from a small Linux with Python 3.12 already installed
FROM python:3.12-slim

# All our files go in /app inside the box
WORKDIR /app

# Install the CPU-only PyTorch first (much smaller than the default GPU version)
RUN pip install --no-cache-dir torch --index-url https://download.pytorch.org/whl/cpu

# Install our libraries
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy our code, policies and database into the box
COPY . .

# Streamlit runs on port 8501
EXPOSE 8501

# The command that starts the app
CMD ["streamlit", "run", "app.py", "--server.address=0.0.0.0", "--server.port=8501", "--server.headless=true"]