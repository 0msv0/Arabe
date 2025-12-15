
Arabe is a backend system built with **Django** and **Django REST Framework** for managing cars and related services.  
The project provides APIs for user authentication, car management, service history, repairs, fuel tracking, wallet charging, online payments, notifications, and reporting.

---

## Features

- **User Management**
  - Phone-based authentication
  - JWT authentication
  - User profile and dashboard
  - Admin dashboard

- **Car Management**
  - Register and manage user cars
  - Track car mileage
  - Mileage-based service reminders

- **Services & Maintenance**
  - Periodic services with reminders (date-based and mileage-based)
  - Repair history management
  - Fuel consumption tracking

- **Wallet & Payments**
  - User wallet with add / deduct operations
  - Online payment integration
  - Bank gateway support via `dgbankgateways`
  - Payment callback handling

- **Notifications**
  - Automatic reminders for upcoming services
  - Scheduled background jobs

- **Other Features**
  - File upload support
  - Logging system with database logging
  - Swagger API documentation

---

## Technology Stack

- Python 3
- Django 4.x
- Django REST Framework
- JWT Authentication (SimpleJWT)
- MySQL
- Redis
- Swagger (drf-yasg)
- dgbankgateways (Iranian payment gateways)

---
