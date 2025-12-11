# образ
FROM python:3.14
# рабочая директория
WORKDIR /app
# копируем зависимости
COPY requirements.txt .
# устанавливаем
RUN pip install --no-cache-dir -r requirements.txt
# копируем весь проект
COPY . .
# запускаем через сервер
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]



