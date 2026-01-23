# Проект микро-веб-сервисов ToDo и ShortenURL

Данный проект объединяет два микросервиса на базе FastAPI:  
  
•   **TODO Service**:    
Управление списком задач  
(создание, просмотр, изменение, удаление задачи, просмотр всех задач).    
  
•   **ShortenURL Service**:  
Сервис сокращения ссылок с возможностью перенаправления  
(сокращение, переадресация с подсчетом кликов, просмотр записи в БД).

---

## 🛠 Технологический стек
•   **Язык**: Python 3, SQLite  
•   **Фреймворк**: FastAPI  
•   **Сервер**: Uvicorn  
•   **Контейнеризация**: Docker + Docker Composer    

---

## 📂 Структура проекта
  
```
. 
├── todo_service/           # Микросервис ToDo
│   ├── main.py             # Код 
│   ├── requirements.txt    # Зависимости
│   └── Dockerfile          # Образ для Docker
├── shorten_service/        # Микросервис сокращения ссылок
│   ├── main.py             # Код 
│   ├── requirements.txt    # Зависимости
│   └── Dockerfile          # Образ для Docker
├── docker-compose.yml      # Файл для запуска обоих сервисов
└── README.md               # Документация (сейчас вы здесь)
```

---

 🚀 **Локальный запуск** (через Python)

Вы можете запустить каждый сервис на локальной машине.
  
1. Подготовка:  
Перейдите в папку нужного сервиса:  
```cd todo_service  # или shorten_service ```  

Создайте и активируйте виртуальное окружение:  
```python -m venv venv  ```  

Для Windows:  
```venv\Scripts\activate ```     
Для Linux и MacOS:  
```source venv/bin/activate```  

Установите зависимости:  
```pip install -r requirements.txt```


 2. Запуск:  
Запустите сервис, указав уникальный порт:  

для ToDo  
```uvicorn main:app --host 127.0.0.1 --port 8000 --reload```  

для ShortenURL  
```uvicorn main:app --host 127.0.0.1 --port 8001 --reload```

---

 🐳 **Запуск через Docker Compose**  

Соберите оба образа и запустите их:

1.  Убедитесь, что установлен Docker Desktop.
2.  В корневой папке проекта выполните команду:  
    ```   docker-compose up --build```      
3.  После запуска сервисы будут доступны по адресам:  
    ToDo-сервис:  http://localhost:8000  
    ShortenURL-сервис: http://localhost:8001

---

 📖 **Автодокументация API (Swagger)**

FastAPI авматически создаст интерактивную документацию,  
где можно протестировать запросы из браузера:

•   TODO API Docs: http://localhost:8000/docs  
•   ShortenURL API Docs: http://localhost:8001/docs

---

 📝 **Основные эндпоинты**

 ToDo сервис (порт 8000)  
•   POST /tasks — Создать новую задачу.  
•   GET /tasks — Получить список всех задач.  
•   GET /tasks/{task_id} — Получить описание задачи по ID.  
•   PUT /tasks/{task_id} — Изменить задачу по ID.  
•   DELETE /tasks/{task_id} — Удалить задачу по ID.  

 ShortenURL сервис (порт 8001)  
•   POST /shorten — Укоротить длинную ссылку.    
•   GET /{short_id} — Перенаправление на оригинальную ссылку.    
•   GET stats/{short_id} — Просмотр данных о ссылке (исходный URL, сокращение, количество кликов) по short_id.  
 
