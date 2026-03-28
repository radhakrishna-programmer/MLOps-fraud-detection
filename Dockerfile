FROM python:3.9-slim

WORKDIR /app

# Copy only requirements first (for caching)
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# Copy only required folders
COPY app/ app/
COPY src/ src/
COPY models/ models/

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]