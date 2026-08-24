# 🏥 Medicare Hub

Medicare Hub is a **Django-based healthcare management web application** designed to help patients manage their healthcare activities through a single platform.

## 🚀 Features

* 👤 Patient registration and login
* 👤 Patient profile management
* 👨‍⚕️ Doctor listing and information
* 📅 Doctor appointment booking
* 💊 Medicine browsing and ordering
* 📋 Prescription upload and management
* ⏰ Medicine reminders
* 🩺 Symptom checker
* 📩 Contact functionality
* 🔐 Django authentication and admin panel

## 🛠️ Technologies Used

* **Python**
* **Django**
* **HTML5**
* **CSS3**
* **SQLite**
* **Django Templates**
* **Git & GitHub**

## 📂 Project Structure

```text
medicare_hub/
│
├── accounts/
├── core/
├── medicare_hub/
├── static/
├── templates/
├── manage.py
├── .gitignore
└── README.md
```

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/Saida2102/medicare_hub.git
cd medicare_hub
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Virtual Environment

**Windows Command Prompt:**

```cmd
venv\Scripts\activate
```

**Git Bash:**

```bash
source venv/Scripts/activate
```

### 4. Install Django

```bash
pip install django
```

### 5. Apply Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Create an Admin User

```bash
python manage.py createsuperuser
```

### 7. Run the Application

```bash
python manage.py runserver
```

Open:

```text
http://127.0.0.1:8000/
```

## 🔐 Django Admin

The admin panel is available at:

```text
http://127.0.0.1:8000/admin/
```

## 🧪 Run Tests

```bash
python manage.py test
```

## 🔄 Git Commands

After making changes:

```bash
git add .
git commit -m "Describe your changes"
git push
```

## 🔮 Future Improvements

* Online doctor consultation
* Payment gateway integration
* Email/SMS appointment notifications
* Advanced symptom analysis
* REST API integration
* Role-based authentication
* PostgreSQL database integration
* Cloud deployment

## 👨‍💻 Author

**Saida Chary**

GitHub: https://github.com/Saida2102

## ⚠️ Disclaimer

Medicare Hub is an educational/software development project. Healthcare-related features such as the symptom checker should not be considered a replacement for professional medical diagnosis or treatment.
