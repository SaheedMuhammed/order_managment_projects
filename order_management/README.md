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

python manage.py makemigrations
python manage.py migrate

##  Run APP

python manage.py runserver


##  API Endpoints

### Authentication
```md
| Method | Endpoint | Description |
|------|--------|------------|
| POST | /api/register/ | Register new customer
| POST | /api/login/ | JWT Login |
| POST | /api/token/refresh/ | Refresh JWT token

#### 1. Register New User
**Method:** `POST`  
**Endpoint:** `/api/register/`  
**Description:** Register a new user with admin or customer role

**Request Payload:**
```json
{
  "username": "newuser",
  "password": "password123",
  "role": "admin"
}
```

**Response (Success - 201):**
```json
{
  "id": 1,
  "username": "newuser",
  "role": "admin"
}
```



### Products (Admin Only)
| Method | Endpoint | Description |
|------|--------|------------|
| GET | /api/products/ | List products
| POST | /api/products/ | Create product
| PUT | /api/products/{id}/ | Update product
| DELETE | /api/products/{id}/ | Delete product

#### 1. List All Products
**Method:** `GET`  
**Endpoint:** `/api/products/`  
**Description:** Get all products (Admin only)

**Headers:**
```
Authorization: Bearer <access_token>
```

**Response (Success - 200):**
```json
[
  {
    "id": 1,
    "name": "Laptop",
    "price": "999.99"
  },
  {
    "id": 2,
    "name": "Mouse",
    "price": "25.50"
  }
]

### Orders

| Method | Endpoint | Description |
|------|--------|------------|
| GET | /api/orders/ | View orders (admin = all, customer = own)
| POST | /api/orders/ | Create order (customer only)
| GET | /api/orders/{id}/ | Retrieve order details
| PUT | /api/orders/{id}/ | Update order (admin only)

#### 1. List Orders
**Method:** `GET`  
**Endpoint:** `/api/orders/`  
**Description:** Admin sees all orders, Customer sees only their own

**Headers:**
```
Authorization: Bearer <access_token>
```

**Response (Success - 200):**
```json
[
  {
    "id": 1,
    "created_at": "2026-01-18T10:30:00Z",
    "items": [
      {
        "product": 1,
        "product_name": "Laptop",
        "quantity": 1,
        "price": "999.99",
        "total_price": "999.99"
      }
    ],
    "total_amount": "999.99"
  }
]
```
### customers

| Method | Endpoint | Description |
|--------|----------|------------|
| POST | /api/customer/change-password/ | Change customer password |
| DELETE | /api/customer/profile/ | Delete customer account |
| POST | /api/orders/ | Place a new order |
| GET | /api/orders/ | View all my orders |
| GET | /api/orders/{order_id}/ | View order details |

#### Place Order
- **Method:** `POST`
- **Endpoint:** `/api/orders/`
- **Description:** Create a new order
- **Role Required:** Customer
- **Authentication:** Required (Bearer Token)

**Request:**
```json
{
  "product_id": 1,
  "quantity": 5,
  "total_price": 500.00
}
```

**Response (201):**
```json
{
  "id": 1,
  "customer_id": 1,
  "product_id": 1,
  "quantity": 5,
  "total_price": 500.00,
  "status": "pending",
  "created_at": "2024-01-19T10:30:00Z"
}
```



