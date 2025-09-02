# 🚀 ViaNest - Travel Booking System

A comprehensive travel booking platform built with Django, featuring advanced search, user management, and booking capabilities.

## ✨ Features

### 🔍 **Advanced Search & Filtering**
- **Searchable City Dropdowns**: 100+ Indian cities with type-to-search functionality
- **Multi-Filter Options**: Travel type, date, price range, and seat availability
- **Real-time Results**: Instant filtering and display of travel options
- **Smart Suggestions**: Route-based recommendations and popular destinations

### 👥 **User Management**
- **User Registration & Authentication**: Secure login system with profile management
- **Profile Photos**: Upload and manage profile pictures with fallback handling
- **Password Management**: Secure password change functionality
- **User Dashboard**: Personalized booking history and preferences

### 🎫 **Travel Booking System**
- **Multiple Transport Types**: Flights, Trains, and Buses
- **Comprehensive Data**: 500+ travel options with realistic pricing
- **Seat Management**: Real-time seat availability tracking
- **Booking History**: Track current, past, and cancelled bookings

## 🛠️ Technology Stack

- **Backend**: Django 4.2.15
- **Database**: MySQL/SQLite 
- **Frontend**: Bootstrap 5, jQuery, Select2
- **Authentication**: Django built-in auth system

## 📋 Prerequisites

- Python 3.8+
- MySQL 
- pip 

## 🚀 Installation

### 1. Clone the Repository
```bash
git clone https://github.com/shreyakarn22/ViaNest.git
cd vianest
```

### 2. Create Virtual Environment
```bash
python -m venv venv

# On Windows
venv\Scripts\activate

# On macOS/Linux
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Environment Setup
Create a `.env` file in the project root:
```env
SECRET_KEY=your-secret-key-here
DEBUG=True
DATABASE_URL=sqlite:///db.sqlite3
# For MySQL: mysql://user:password@localhost/vianest
```

### 5. Database Setup
```bash
# Run migrations
python manage.py makemigrations
python manage.py migrate

# Create superuser (optional)
python manage.py createsuperuser

```

### 6. Run the Application
```bash
python manage.py runserver
```

Visit `http://127.0.0.1:8000/` in your browser.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request


