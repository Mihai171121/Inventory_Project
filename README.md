# 📦 Inventory Management System

A comprehensive Django-based inventory management system with real-time location tracking, delivery management, and smart notifications.

![Django](https://img.shields.io/badge/Django-5.0.14-green.svg)
![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-blue.svg)

## 🌟 Features

### 📍 Location Management
- **Multi-location inventory tracking** across cities and buildings
- **Google Maps integration** for visual location display
- **Automatic geocoding** for addresses
- **Interactive maps** showing product locations with color-coded markers

### 📦 Inventory Management
- **Product tracking** with SKU, quantity, and location details
- **Multi-user support** with individual inventories
- **Search and filter** by name, SKU, city, or building
- **CSV export** functionality
- **Move history tracking** for all product relocations

### 🚚 Delivery System
- **Create deliveries** with source and destination tracking
- **Status management**: In Progress, Finished, Cancelled
- **Automatic stock updates** when deliveries are completed or cancelled
- **Delivery history** and detailed tracking

### 🔔 Smart Notifications
- **Low stock alerts** (configurable thresholds)
- **Critical stock warnings**
- **Delivery status updates**
- **Item movement notifications**
- **Real-time notification badge** in navigation
- **Customizable notification settings** per user

### 👥 User Management
- **User registration** and authentication
- **Admin panel** for city and building management
- **Role-based access control** (Staff/Admin features)
- **Per-user notification preferences**

## 🚀 Installation

### Prerequisites
- Python 3.11 or higher
- pip (Python package manager)
- Google Maps API key (optional, for map features)

### Setup Steps

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/inventory-project.git
   cd inventory-project
   ```

2. **Create and activate virtual environment**
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate

   # Linux/Mac
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   ```bash
   # Copy the example file
   cp .env.example .env
   
   # Edit .env and add your Google Maps API keys
   ```

5. **Run database migrations**
   ```bash
   python manage.py migrate
   ```

6. **Create a superuser**
   ```bash
   python manage.py createsuperuser
   ```

7. **Run the development server**
   ```bash
   python manage.py runserver
   ```

8. **Access the application**
   - Open your browser and go to: `http://127.0.0.1:8000`
   - Login page: `http://127.0.0.1:8000/accounts/login/`
   - Admin panel: `http://127.0.0.1:8000/admin/`

## 🗺️ Google Maps Setup

To enable map features, you need to configure Google Maps API:

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select an existing one
3. Enable the following APIs:
   - Maps JavaScript API
   - Geocoding API
4. Create an API key
5. Add the API key to your `.env` file:
   ```
   GOOGLE_MAPS_API_KEY=your_api_key_here
   GOOGLE_GEOCODING_API_KEY=your_api_key_here
   ```

For detailed instructions, see [SETUP_GOOGLE_MAPS.md](SETUP_GOOGLE_MAPS.md)

## 📚 Usage

### Managing Inventory

1. **Add Items**: Navigate to "Create Item" and fill in the details
2. **View Items**: See all your items in the main dashboard
3. **Filter Items**: Use search and filter options by city, building, or keyword
4. **Move Items**: Track item movements between locations
5. **Export Data**: Download your inventory as CSV

### Using the Map

1. Navigate to the **Map** page
2. View all items with location coordinates on an interactive map
3. Filter by city or building to focus on specific locations
4. Color-coded markers indicate stock levels:
   - 🔵 Blue: Normal stock
   - 🔴 Red: Low stock (< 10 units)

### Managing Deliveries

1. **Create Delivery**: Select an item and quantity
2. **Track Status**: Monitor delivery progress
3. **Update Destination**: Add destination details during transit
4. **Complete/Cancel**: Finish or cancel deliveries with automatic stock updates

### Notifications

- Click the 🔔 bell icon to view notifications
- Configure notification preferences in settings
- Set custom thresholds for low stock alerts

## 🛠️ Management Commands

The project includes several useful management commands:

```bash
# Populate database with sample data
python manage.py populate_db

# Merge duplicate cities
python manage.py merge_duplicate_cities
```

## 📁 Project Structure

```
inventory-project/
├── app/                      # Main application
│   ├── management/          # Custom Django commands
│   ├── migrations/          # Database migrations
│   ├── static/             # Static files (CSS, JS)
│   ├── templates/          # HTML templates
│   ├── admin.py           # Admin configuration
│   ├── forms.py           # Django forms
│   ├── models.py          # Database models
│   ├── signals.py         # Django signals
│   ├── urls.py            # URL routing
│   ├── utils.py           # Utility functions
│   └── views.py           # View controllers
├── inventory/              # Project settings
│   ├── settings.py        # Django settings
│   ├── urls.py            # Root URL configuration
│   └── wsgi.py            # WSGI configuration
├── templates/             # Global templates
├── .env.example          # Example environment variables
├── .gitignore           # Git ignore rules
├── manage.py            # Django management script
├── requirements.txt     # Python dependencies
└── README.md           # This file
```

## 🔒 Security Notes

- **Never commit `.env` file** to version control
- **Change SECRET_KEY** in production
- **Set DEBUG = False** in production
- **Configure ALLOWED_HOSTS** properly
- **Use HTTPS** in production
- **Secure your API keys**

## 🧪 Testing

For testing instructions, see [TESTING_GUIDE.md](TESTING_GUIDE.md)

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👨‍💻 Author

Your Name - [GitHub Profile](https://github.com/yourusername)

## 🙏 Acknowledgments

- Django Framework
- Google Maps API
- Font Awesome Icons
- All contributors and testers

## 📞 Support

If you have any questions or issues, please open an issue on GitHub.

---

Made with ❤️ using Django

