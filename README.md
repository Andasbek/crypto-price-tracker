# 📈 Crypto Price Tracker (BTC/USDT)

Проект отслеживает цену BTC/USDT с Binance, сохраняет её в MongoDB и отображает график в реальном времени через веб-интерфейс Flask.  
В комплекте также есть **Mongo Express** — веб-интерфейс для просмотра и управления базой данных.

---

## 🔹 Структура проекта

```

train\_compose/
├── ckecker/           # Сервис для сбора данных
│   ├── app.py
│   └── requirements.txt
│
├── plot/              # Flask-приложение для отображения графика
│   ├── app.py
│   ├── requirements.txt
│   └── templates/
│       └── index.html
│
├── mongo\_data/        # Данные MongoDB (volume)
├── docker-compose.yml

````

---

## 🔹 Сервисы

1. **mymongo** – база данных MongoDB (порт 27017)
2. **ckecker** – сервис, который каждые 5 секунд получает цену BTC/USDT с Binance и сохраняет в MongoDB
3. **plot** – Flask-приложение, отображающее график цен через браузер (порт 5001)
4. **mongo-express** – веб-интерфейс для управления MongoDB (порт 8081)

---

## 🚀 Запуск проекта

1️⃣ **Остановить и очистить старые контейнеры (если запускали раньше)**

```bash
docker-compose down -v
````

2️⃣ **Собрать и запустить проект в фоне**

```bash
docker-compose up --build -d
```

3️⃣ **Проверить, что все контейнеры запущены**

```bash
docker ps
```

Пример:

```
CONTAINER ID   NAME             STATUS         PORTS
abc123         plot             Up 10s        0.0.0.0:5001->5000/tcp
def456         ckecker          Up 10s
ghi789         mongo-express    Up 10s        0.0.0.0:8081->8081/tcp
jkl012         mymongo          Up 10s        0.0.0.0:27017->27017/tcp
```

---

## 🌐 Доступ к сервисам

* **Flask-график**: [http://localhost:5001](http://localhost:5001)
  Отображает график BTC/USDT с автообновлением каждые 5 секунд.

* **Mongo Express**: [http://localhost:8081](http://localhost:8081)
  Логин: `root`
  Пароль: `example`

* **MongoDB**: `mongodb://root:example@localhost:27017`

---

## 🗄️ Работа с MongoDB

Через Mongo Express можно:

* Просматривать коллекции и документы
* Удалять и добавлять данные
* Писать простые фильтры (`find`)

Через консоль можно подключиться к базе:

```bash
mongo "mongodb://root:example@localhost:27017"
use crypto_database
db.btc_usdt_prices.find().pretty()
```

---

## 📦 Остановка проекта

```bash
docker-compose down
```

Для полной очистки базы данных:

```bash
docker-compose down -v
```

---

## 🔹 Примечания

* Внешний порт Flask-сервиса — **5001**, потому что на macOS порт 5000 часто занят системой.
* Данные хранятся в `./mongo_data` и сохраняются после перезапуска контейнеров.
* `ckecker` использует публичный Binance API для получения цены BTC/USDT каждые 5 секунд.
* Mongo Express позволяет удобно контролировать базу данных через браузер.

---

## 📊 Схема архитектуры проекта

```
[BINANCE API] --> [ckecker] --> [MongoDB (mymongo)] <-- [plot (Flask)]
                                           |
                                           +--> [Mongo Express]
```

* **ckecker** собирает данные и пишет их в MongoDB
* **plot** показывает график на [http://localhost:5001](http://localhost:5001)
* **mongo-express** позволяет управлять базой на [http://localhost:8081](http://localhost:8081)

## 📸 Скриншоты

### 1. График BTC/USDT в реальном времени
![Flask Chart](screenshots/flask_chart.png)

### 2. Веб-интерфейс Mongo Express
![Mongo Express](screenshots/mongo_express.png)

### 3. Архитектура проекта
![Architecture](screenshots/architecture.png)

