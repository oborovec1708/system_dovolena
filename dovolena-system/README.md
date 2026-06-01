# Správa dovolených

Moderní, rychlá a bezpečná webová aplikace pro správu zaměstnanců a jejich dovolených. Projekt je postavený na Pythonu a **FastAPI** a demonstruje čistou architekturu, bezpečné přihlašování a automatickou přípravu databáze.

## 🚀 Hlavní funkce

* **FastAPI Framework:** Vysoký výkon, asynchronní zpracování požadavků a automaticky generovaná interaktivní API dokumentace (Swagger UI).
* **Bezpečné přihlašování:** Autentizace pomocí JWT (JSON Web Tokens) s bezpečným šifrováním hesel přes `bcrypt`.
* **Správa rolí (RBAC):** Různé úrovně oprávnění (Super Admin, Admin, Klient/Zaměstnanec) se specifickými přístupy.
* **Automatické plnění databáze (Seeding):** Vestavěný Python skript pro okamžitou inicializaci SQLite databáze a vygenerování testovacích uživatelů.
* **Konfigurace prostředí:** Bezpečná správa tajných klíčů a nastavení pomocí `.env` souborů.

## 🛠️ Použité technologie

* **Jazyk:** Python 3.9+
* **Framework:** FastAPI
* **Databáze:** SQLite (vestavěná)
* **Bezpečnost:** PyJWT, Passlib (bcrypt)
* **Server:** Uvicorn

## ⚙️ Jak spustit projekt lokálně

Postupujte podle těchto kroků pro spuštění vývojového prostředí na vašem počítači.

### 1. Stažení repozitáře (Clone)

git clone https://github.com/vaseuzivatelskejmeno/nazev-repozitare.git
cd nazev-repozitare

### 2. Nastavení virtuálního prostředí

python -m venv venv
source venv/bin/activate  # Ve Windows použijte: venv\Scripts\activate
pip install -r requirements.txt


### 3. Proměnné prostředí

Vytvořte soubor `.env` v hlavním adresáři podle připravené šablony:
cp .env.example .env
*(Nezapomeňte do souboru `.env` doplnit své tajné klíče).*

### 4. Inicializace databáze a testovacích uživatelů

Spusťte připravený skript pro vytvoření tabulek a výchozích testovacích účtů:

python init_db.py

*Tento skript automaticky vygeneruje tři testovací účty: `superadmin@test.cz`, `admin@test.cz` a `employee@test.cz` (Heslo pro všechny je: `test1234`).*

### 5. Spuštění serveru

uvicorn app.main:app --reload

Systém poběží na adrese `http://localhost:8000`.

### 6. Spuštění přes Docker (Alternativa)
Projekt je plně připravený pro kontejnerizaci. Pro spuštění přes Docker stačí jediný příkaz:

docker-compose up -d --build

V tomto případě je port namapovaný jinak, aby nedocházelo ke kolizím. Systém poběží na adrese `http://localhost:8001`.

## 👨‍💻 Autor

Vyvinul **Ondřej Borovec**