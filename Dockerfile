
FROM python:3.11-slim

WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends \
    nodejs \
    npm \
    git \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY data_prep.py train.py evaluate.py ./
COPY scripts/ ./scripts/
COPY visualize/ ./visualize/
COPY tests/ ./tests/
COPY .env.example ./

CMD ["python", "train.py"]
