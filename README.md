# 📚 FastAPI SQLite CRUD Project

A FastAPI project implementing **CRUD operations** (Create, Read, Update, Delete) for a Books database using **SQLAlchemy** and **SQLite**.  
It demonstrates how to integrate a FastAPI backend with a relational database and exposes interactive API documentation via **Swagger UI**.

---

## 📊 Project Architecture

```text
+-------------------+
|   FastAPI App     | <-- Handles API Requests
+-------------------+
         |
         v
+-------------------+
|  SQLAlchemy ORM   | <-- Maps Python classes to DB tables
+-------------------+
         |
         v
+-------------------+
|   SQLite DB       | <-- Stores Books Data
+-------------------+
```

---

## ⚙️ Installation & Setup

1. **Clone the repo**
   ```bash
   git clone https://github.com/mohit7soni/fastapi-sqlite-crud.git
   cd fastapi-sqlite-crud
   ```

2. **Create & activate a virtual environment**
   ```bash
   python -m venv venv
   # On Windows PowerShell
   venv\Scripts\Activate.ps1
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the server**
   ```bash
   uvicorn main:app --reload
   ```

---

## 🚀 Usage

- Open your browser at:  
  👉 [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) for **Swagger UI**  
  👉 [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc) for **ReDoc**  

---

## 🔑 API Endpoints

| Method | Endpoint       | Description                |
|--------|----------------|----------------------------|
| GET    | `/`            | Get all books              |
| POST   | `/`            | Create a new book          |
| PUT    | `/{book_id}`   | Update a book by ID        |
| DELETE | `/{book_id}`   | Delete a book by ID        |

---

## 📂 Project Structure

```
fastapi-sqlite-crud/
│── main.py          # FastAPI app with endpoints
│── models.py        # SQLAlchemy models (Books table)
│── database.py      # Database connection setup
│── requirements.txt # Project dependencies
└── README.md        # Project documentation
```

---

## 📝 Future Improvements
- ✅ Add user authentication (JWT)  
- ✅ Implement pagination for books  
- ✅ Migrate from SQLite to PostgreSQL for production use  

---

## 👨‍💻 Author
**Mohit Soni**  
📌 GitHub: [mohit7soni](https://github.com/mohit7soni)
