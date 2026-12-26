FROM python:3.12-slim

WORKDIR /app

# Create directory for persistent SQLite database
RUN mkdir -p /app/data

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .

EXPOSE 5000

CMD ["python", "app.py"]
