FROM python:3.12-slim
WORKDIR /app
RUN pip install "fastapi[standard]"
COPY app.py TriageResults.csv ./
CMD ["fastapi", "run", "app.py", "--port", "8000"]