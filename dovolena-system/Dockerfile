# Použijeme lehkou verzi Pythonu
FROM python:3.11-slim

# Nastavíme pracovní složku uvnitř kontejneru
WORKDIR /app

# Nejdřív zkopírujeme seznam knihoven a nainstalujeme je
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Zkopírujeme zbytek tvé aplikace
COPY . .

# Příkaz pro spuštění aplikace (předpokládá se soubor main.py a instance app)
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--proxy-headers", "--forwarded-allow-ips", "*"]
