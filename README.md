<div align="center">
  <h3>🚀 Современный Fullstack Messenger на стеке FastAPI + React + Redis</h3>
</div>

<hr />

## 📖 О проекте
**FastReact Chat** — это не просто учебный проект, а полноценная архитектура мессенджера реального времени. Система построена на асинхронных веб-сокетах с безопасной авторизацией и быстрым кэшированием истории.

### 🌟 Ключевые возможности:
- ⚡ **Real-time Engine:** Мгновенный обмен данными через WebSockets.
- 🕒 **Smart History:** Автоматическая подгрузка последних 50 сообщений из Redis при входе.
- 🔑 **Secure Auth:** Регистрация и логин с использованием JWT (Access & Refresh tokens) и хешированием паролей (Bcrypt).
- 🎨 **Modern UI:** Адаптивный дизайн, вдохновленный Telegram и WhatsApp.
- 📜 **Logging:** Профессиональное логирование всех событий через Loguru.

<hr />

## 🛠 Технический стек

<table width="100%">
  <tr>
    <td width="50%" valign="top">
      <h4>📦 Backend (Python)</h4>
      <ul>
        <li><b>FastAPI</b> — ядро и API</li>
        <li><b>SQLAlchemy 2.0</b> — асинхронная ORM</li>
        <li><b>Redis</b> — хранилище истории чата</li>
        <li><b>PyJWT</b> — безопасность и токены</li>
        <li><b>Alembic</b> — миграции БД</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h4>💻 Frontend (JavaScript)</h4>
      <ul>
        <li><b>React</b> — UI компоненты</li>
        <li><b>Axios</b> — HTTP запросы</li>
        <li><b>WebSockets</b> — живое соединение</li>
        <li><b>CSS3</b> — адаптивная верстка</li>
      </ul>
    </td>
  </tr>
</table>

<hr />

## 🚀 Быстрый старт

### 1️⃣ Запуск инфраструктуры (Docker)
```bash
docker run -d --name redis-chat -p 6379:6379 redis
```

### 2️⃣ Backend
```bash
cd backend
pip install -r requirements.txt
# Создайте .env на основе примера
uvicorn src.main:app --reload
```

### 3️⃣ Frontend
```bash
cd frontend
npm install
npm start
```

<hr />

