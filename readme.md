# EduAI — LMS Platform & AI Course Generator API

🌐 **Language / Язык:** [English](#-english) | [Русский](#-русский)

---

## 🇬🇧 English

**EduAI** is a backend REST API for an online learning platform (LMS) with an integrated AI assistant capable of generating structured courses, lessons, quizzes, and assignments using LLMs.

### ✨ Key Features

* **Authentication & Custom User Model:**
  * Email-based authentication using `AbstractUser` and JWT tokens (`SimpleJWT`: register, login, refresh, profile).
  * Atomic user request limits (`ai_limit`) updated safely via database `F()` expressions to prevent race conditions.
* **LMS Core (`courses`):**
  * Full CRUD for Courses, Lessons, Practical Tasks, Quizzes, and Quiz Options.
  * Unified automatic content ordering (`position` auto-increment across lessons, tasks, and quizzes within a course).
  * Nested serialization (`CourseDetailSerializer`) for retrieving an entire course structure in a single request.
  * Bulk creation for quiz options (strict validation requiring exactly 4 options per quiz).
* **Role-Based & Object-Level Security:**
  * Custom DRF permissions (`IsAdminOrTeacherOrReadOnly`, `IsSlover`) ensuring only course creators or admins can modify course materials, while students can only submit and view their own solutions.
  * Anti-cheat protection: correct quiz flags (`is_correct`) are `write_only` and hidden from GET responses.
  * Serializer-level ownership validation preventing teachers from adding materials to someone else's course.
* **AI Agent & Course Generation (`ai`):**
  * AI assistant router (`Service.chat`) supporting multiple modes: Q&A, course catalog search, and automated course generation.
  * Strict **Structured Outputs** enforced via **Pydantic v2** JSON schemas (`model_json_schema`, `model_validate_json`, and custom `AfterValidator` checks).
  * Multi-step generation pipeline: Course Plan → 6 Theoretical Lessons → Quizzes → Practical Task, automatically persisted to PostgreSQL.
  * Persistent user–AI conversation history (`ChatHistory`) stored in the database.

### 🛠 Tech Stack

* **Backend:** Python 3.12, Django 5, Django REST Framework (DRF)
* **Database:** PostgreSQL
* **Auth:** `djangorestframework-simplejwt`
* **AI Integration:** OpenAI Python SDK (compatible with DeepSeek / OpenAI-compatible APIs), Pydantic v2
* **Infrastructure:** Docker

### 📌 Main API Endpoints

| Module | Endpoint | Description |
| :--- | :--- | :--- |
| **Users** | `POST /api/users/register/` | Register a new user |
| **Users** | `POST /api/users/login/` | Obtain JWT access & refresh tokens |
| **Users** | `POST /api/users/refresh/` | Refresh JWT token |
| **Users** | `GET /api/users/me/` | Get current user profile |
| **Courses** | `/api/courses/` | CRUD for courses (detail view includes lessons, tasks, quizzes) |
| **Courses** | `/api/lessons/` | CRUD for lessons |
| **Courses** | `/api/tasks/` | CRUD for practical tasks |
| **Courses** | `/api/quizzes/` | CRUD for quizzes |
| **Courses** | `/api/quiz-options/` | Manage quiz options (supports bulk create of 4 options) |
| **Courses** | `/api/submissions/` | Submit and view student task solutions |
| **AI** | `GET / POST /api/ai/chat/` | Interact with AI assistant / trigger course generation |

### 🚀 Getting Started

#### 1. Clone the repository
```bash
git clone https://github.com/<your-username>/<your-repo>.git
cd <your-repo>
```

#### 2. Configure environment variables
Create a `.env` file in the project root:
```env
DJANGO_SECRET_KEY=your_secret_key

DB_ENGINE=django.db.backends.postgresql
DB_NAME=eduai_db
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=db
DB_PORT=5432

AI_URL=https://api.deepseek.com
AI_API_KEY=your_api_key
AI_MODEL=deepseek-chat
AI_MODEL_LIGHT=deepseek-chat
AI_MODEL_MEDIUM=deepseek-chat
AI_MODEL_HEAVY=deepseek-chat
```

#### 3. Run with Docker
```bash
docker compose up --build
```

#### 4. Run locally (without Docker)
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -r requirements.txt

python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

---

## 🇷🇺 Русский

**EduAI** — серверная часть (REST API) для образовательной платформы (LMS) со встроенным ИИ-ассистентом, который умеет автоматически генерировать структуру курсов, уроки, тесты и практические задания.

### ✨ Основной функционал

* **Пользователи и аутентификация:**
  * Кастомная модель пользователя (`AbstractUser`) с входом по email и JWT-авторизацией (`SimpleJWT`: регистрация, логин, обновление токена, профиль).
  * Атомарное списание лимита запросов к ИИ (`ai_limit`) через SQL-выражение `F()` для защиты от гонки запросов (race condition).
* **Ядро образовательной платформы (`courses`):**
  * Полный CRUD для курсов, уроков, заданий, квизов и вариантов ответов.
  * Сквозная автоматическая нумерация контента внутри курса (`position` рассчитывается автоматически для уроков, заданий и квизов).
  * Вложенная сериализация (`CourseDetailSerializer`) для отдачи всей структуры курса одним запросом.
  * Массовое (bulk) создание вариантов ответа для квиза (строгая проверка на ровно 4 варианта за один запрос).
* **Безопасность и права доступа:**
  * Кастомные DRF Permissions (`IsAdminOrTeacherOrReadOnly`, `IsSlover`): редактировать материалы могут только создатели курса или администраторы; студенты видят и отправляют только свои решения.
  * Защита от списывания: поле правильного ответа (`is_correct`) настроено как `write_only` и скрывается в GET-запросах.
  * Валидация на уровне сериализаторов, запрещающая привязывать уроки и тесты к чужим курсам.
* **ИИ-ассистент и генератор курсов (`ai`):**
  * ИИ-маршрутизатор (`Service.chat`), выбирающий нужное действие на основе запроса пользователя: обычный диалог, поиск по существующим курсам или запуск генерации нового курса.
  * Жесткий контроль формата ответов LLM (**Structured Outputs**) через JSON-схемы **Pydantic v2** (`model_json_schema`, `model_validate_json`, кастомный `AfterValidator` для проверки наличия ровно одного правильного ответа).
  * Многоэтапная генерация: План курса → 6 теоретических уроков → Квизы → Практическое задание с автоматическим сохранением всех сущностей в PostgreSQL.
  * Сохранение истории диалогов с ИИ (`ChatHistory`) в базу данных.

### 🛠 Стек технологий

* **Backend:** Python 3.12, Django 5, Django REST Framework (DRF)
* **База данных:** PostgreSQL
* **Авторизация:** `djangorestframework-simplejwt`
* **Работа с ИИ:** OpenAI Python SDK (поддержка DeepSeek и любых OpenAI-совместимых API), Pydantic v2
* **Инфраструктура:** Docker

### 📌 Основные эндпоинты

| Модуль | Эндпоинт | Описание |
| :--- | :--- | :--- |
| **Users** | `POST /api/users/register/` | Регистрация нового пользователя |
| **Users** | `POST /api/users/login/` | Получение JWT access и refresh токенов |
| **Users** | `POST /api/users/refresh/` | Обновление JWT токена |
| **Users** | `GET /api/users/me/` | Получение данных текущего пользователя |
| **Courses** | `/api/courses/` | CRUD курсов (детальный просмотр отдает уроки, таски и квизы) |
| **Courses** | `/api/lessons/` | CRUD уроков |
| **Courses** | `/api/tasks/` | CRUD практических заданий |
| **Courses** | `/api/quizzes/` | CRUD квизов |
| **Courses** | `/api/quiz-options/` | Варианты ответов (bulk-создание 4 вариантов) |
| **Courses** | `/api/submissions/` | Отправка и просмотр решений студентов |
| **AI** | `GET / POST /api/ai/chat/` | Чат с ИИ-ассистентом и генерация курсов |

### 🚀 Запуск проекта

#### 1. Клонирование репозитория
```bash
git clone https://github.com/<your-username>/<your-repo>.git
cd <your-repo>
```

#### 2. Настройка переменных окружения
Создайте файл `.env` в корне проекта:
```env
DJANGO_SECRET_KEY=your_secret_key

DB_ENGINE=django.db.backends.postgresql
DB_NAME=eduai_db
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=db
DB_PORT=5432

AI_URL=https://api.deepseek.com
AI_API_KEY=your_api_key
AI_MODEL=deepseek-chat
AI_MODEL_LIGHT=deepseek-chat
AI_MODEL_MEDIUM=deepseek-chat
AI_MODEL_HEAVY=deepseek-chat
```

#### 3. Запуск через Docker
```bash
docker compose up --build
```

#### 4. Локальный запуск (без Docker)
```bash
python -m venv .venv
source .venv/bin/activate  # Для Windows: .venv\Scripts\activate
pip install -r requirements.txt

python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
``` 