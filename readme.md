
# 🧠 TinderPlusBot – Technical Documentation

## 📌 Overview
**TinderPlusBot** is a Telegram-based matchmaking bot written in Python using the `python-telegram-bot` library. Users can view potential matches and take actions like **Like**, **Skip**, or **Report**. Reports are sent to an admin via Telegram.

---

## ⚙️ Features

| Feature            | Description                                                                 |
|--------------------|-----------------------------------------------------------------------------|
| `/start` command   | Starts the interaction and shows a sample match                             |
| Like / Skip        | Buttons allow user to respond to match suggestions                          |
| Report             | Notifies the admin (via Telegram) with a report alert                       |
| Admin Alert        | Alerts sent to admin when a report is filed                                 |
| Rate Limiting      | Built-in logic can be extended to limit user actions                        |
| MongoDB Ready      | Code architecture prepared to support MongoDB for user profiles and matches |

---

## 🧱 Tech Stack

| Component        | Tool/Library                  |
|------------------|-------------------------------|
| Language         | Python 3.11                   |
| Bot Framework    | python-telegram-bot (v20+)    |
| Environment      | `python-dotenv`               |
| Admin Panel (UI) | Flask (planned)               |
| Database         | MongoDB (planned integration) |
| Deployment       | Docker-ready, Render/Fly.io   |

---

## 📂 File Structure

```
tinderplusbot_full/
├── main.py              # Main bot logic
├── models.py            # MongoDB integration (future)
├── rate_limiter.py      # Rate limiting logic (future)
├── .env                 # Secrets and configuration
├── Dockerfile           # Docker build
├── requirements.txt     # Python dependencies
└── admin_panel/
    ├── app.py           # Flask admin panel (future)
    └── templates/       # Login and dashboard templates
```

---

## 🔐 .env Configuration

```
TELEGRAM_BOT_TOKEN=your_bot_token
MONGO_URI=mongodb://localhost:27017
DB_NAME=tinderplus
ADMIN_CHAT_ID=123456789
RATE_LIMIT=10
```

---

## 🚦 How It Works

### 1. Start the bot
User sends `/start`. Bot shows a match suggestion with:

- Name
- Age
- Bio
- Inline buttons: ❤️ Like, ❌ Skip, 🚫 Report

### 2. Button Handling
- **Like**: Responds with a confirmation message.
- **Skip**: Acknowledges the skip.
- **Report**: Sends a report alert to the admin (configured via `ADMIN_CHAT_ID`).

---

## 🛠️ Future Enhancements

- ✅ Profile registration (photo, name, age, gender)
- ✅ Match history and mutual match messaging
- ✅ Swipe limits per hour (using `rate_limiter.py`)
- ✅ Admin panel (list of users, reports, stats)
- ✅ Language support (Tamil + English)
- ✅ Host-ready for Render, Fly.io, Docker

---

## ▶️ How to Run

```bash
# Install dependencies
pip install -r requirements.txt

# Start the bot
python main.py
```

---

## 🐳 Docker Support

```dockerfile
FROM python:3.11
WORKDIR /app
COPY . .
RUN pip install -r requirements.txt
CMD ["python", "main.py"]
```

---

## 📬 Contact

For questions or contributions, reach out to the project maintainer.

---
