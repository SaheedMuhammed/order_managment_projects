# Order Management API

## About This Project

This project is a simple Order Management System API.
### Key Features
- Fully API-based
-  Role-based authentication:
1. Admin
- Manage products
- View & update all orders
2.  Customer
- Register & login
- Place orders
- View only their own orders

##  Install Dependencies
```bash
pip install -r requirements.txt
```
##  Run Migrations
After installing dependencies and configuring settings:
```bash
python manage.py makemigrations
python manage.py migrate
```
##  Run APP
```bash
python manage.py runserver
```
##  URLS
### Authentication
```md
| Method | Endpoint | Description |
|------|--------|------------|
| POST | /api/register/ | Register new customer
| POST | /api/login/ | JWT Login |
| POST | /api/token/refresh/ | Refresh JWT token

### Products (Admin Only)
| Method | Endpoint | Description |
|------|--------|------------|
| GET | /api/products/ | List products
| POST | /api/products/ | Create product
| PUT | /api/products/{id}/ | Update product
| DELETE | /api/products/{id}/ | Delete product

### Orders
| Method | Endpoint | Description |
|------|--------|------------|
| GET | /api/orders/ | View orders (admin = all, customer = own)
| POST | /api/orders/ | Create order (customer only)
| GET | /api/orders/{id}/ | Retrieve order details
| PUT | /api/orders/{id}/ | Update order (admin only)
