FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY processing_service/preprocess.py .
COPY processing_service/aggregate.py .

CMD sh -c "python preprocess.py && python aggregate.py"