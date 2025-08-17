## 📝 To-Do App

A simple To-do web application built with Flask and SQLite.
Users can add, complete/uncomplete and delete tasks easily.

## 🚀 Features

- ➕ Add new tasks
- ✅ Mark tasks as completed/uncompleted
- 🗑️ Delete tasks
- 💾 All tasks stored in a SQLite database

## ⚙️ Technologies Used

- Python
- Flask
- SQLite
- SQLAlchemy

## 📦 Installation
1. **Clone the repository**
    ```bash
    git clone https://github.com/sylviachristel/ToDo-App.git
    cd ToDoApp
    ```

2. **Create a virtual environment**
    ```bash
    python -m venv venv
    source venv/bin/activate #Mac/Linux
    venv\Scripts\activate #Windows
    ```

3. **Install dependencies**
    ```bash
    pip install flask flask_sqlalchemy
    ```

4. **Run the application**
    ```bash
    python app.py
    ```

5. **Open your browser and go to:**
    [http://127.0.0.1:5000/]

## Screenshots
![Login Page](screenshots/main.png)
![Conpleted Task](screenshots/completed.png)
![Not Completed Task](screenshots/notcompleted.png)
