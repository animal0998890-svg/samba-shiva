# 🌾 Digital Farm Management Portal

A premium, interactive web application built with **Streamlit** and **SQLite** for modern farm operations. This portal provides real-time livestock tracking, biosecurity compliance monitoring, and automated health alerts with a stunning, high-performance UI.

## ✨ Key Features

- **📊 Executive Dashboard**: Real-time metrics for livestock distribution (Pigs & Poultry) and biosecurity health scores.
- **🐖 Animal Management**: Comprehensive tracking of animal records, age, and health status updates.
- **💉 Vaccination Tracker**: Manage vaccination schedules with automated upcoming and overdue alerts.
- **🛡️ Biosecurity Portal**: Digital checklists and visitor entry logs with a focus on sanitation compliance.
- **🚨 Disease Alert System**: Intelligent risk analysis based on livestock health trends.
- **📋 Activity Log**: Complete audit trail of all portal actions.

## 🎨 Premium UI/UX

This application features a custom-designed interface optimized for engagement:
- **Dynamic Backgrounds**: Animated moving leaves and glassmorphism cards for a modern, organic feel.
- **Interactive Micro-animations**: "Bouncy" hover effects and floating transitions on all buttons and cards.
- **Dark Mode Sidebar**: High-contrast navigation system with responsive hover states.
- **Mobile Responsive**: Built to work seamlessly across desktops, tablets, and mobile devices.

## 🛠️ Installation & Setup

### 1. Clone the Repository
```bash
git clone https://github.com/your-username/digital-farm-management.git
cd digital-farm-management
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Seed the Database (Optional)
To populate the portal with rich demo data for testing:
```bash
python seed_db.py
```

### 4. Run the Application
```bash
streamlit run app.py
```

## 📂 Project Structure

- `app.py`: Main application logic and UI styling.
- `seed_db.py`: Database initialization and demo data generation tool.
- `.streamlit/config.toml`: Application configuration.
- `requirements.txt`: Python package dependencies.
- `.gitignore`: Standard exclusions for clean version control.

## 🛡️ License
Distributed under the MIT License. See `LICENSE` for more information.

---
*Built with ❤️ for modern agriculture.*
