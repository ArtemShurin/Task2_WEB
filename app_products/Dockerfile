FROM python:3.11-slim

WORKDIR /app

# зависимости системы
RUN apt-get update && apt-get install -y gcc

# копируем зависимости
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# копируем код
COPY . .

# запуск
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]