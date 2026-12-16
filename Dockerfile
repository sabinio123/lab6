# Obraz bazowy z Pythonem
FROM python:3.11-slim

WORKDIR /app

# Instalujemy zależności przed kopiowaniem kodu, aby wykorzystać cache warstw.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Kopiujemy moduły pipeline'u i skrypt serwisowy.
COPY data_prep.py train.py evaluate.py ./
COPY scripts/ ./scripts/
COPY visualize/ ./visualize/
COPY .env.example ./

# Domyślnie uruchamiany jest trening.
CMD ["python", "train.py"]
