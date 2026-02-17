# API Documentation - Supermarket Billing System

## Base URL
```
http://localhost:5000
```

---

## Authentication

### Staff Login
**Endpoint**: `POST /login`

**Request**:
```json
{
    "staff_name": "staff1",
    "password": "1234"
}
```

**Response** (Success):
```json
{
    "success": true
}
```

**Response** (Failure):
```json
{
    "success": false,
    "message": "Invalid credentials"
}
```

### Admin Login
**Endpoint**: `POST /admin-login`

**Request**:
```json
{
    "admin_name": "admin",
    "password": "admin123"
}
```

**Response** (Success):
```json
{
    "success": true
}
```

### Logout
**Staff**: `GET /logout`
**Admin**: `GET /admin-logout`

---

## Pages

### Staff Pages
- `GET /` - Home page
- `GET /login` - Staff login
- `GET /billing` - Billing interface
- `GET /payment` - Payment page
- `GET /receipt/<bill_id>` - View receipt
- `GET /dashboard` - Dashboard

### Admin Pages
- `GET /admin-login` - Admin login
- `GET /admin` - Admin panel
- `GET /admin-logout` - Logout

---

## API Endpoints

### Products

#### Get All Products (Staff)
**Endpoint**: `GET /api/products`

**Headers**:
```
Authorization: Session (staff login required)
```

**Response**:
```json
[
    {
        "id": 1,
        "name": "Tomato",
        "category": "Vegetables",
        "price": 30,
        "stock": 37.0,
        "image": "https://...",
        "unit": "kg"
    },
    ...
]
```

#### Get All Categories
**Endpoint**: `GET /api/categories`

**Response**:
```json
[
    "Vegetables",
    "Fruits",
    "Groceries",
    "Dairy_Products"
]
```

#### Get Products by Category
**Endpoint**: `GET /api/products/category/<category>`

**Headers**:
```
Authorization: Session (staff login required)
```

**Example**: `GET /api/products/category/Vegetables`

**Response**:
```json
[
    {
        "id": 1,
        "name": "Tomato",
        "category": "Vegetables",
        "price": 30,
        "stock": 37.0,
        "image": "https://...",
        "unit": "kg"
    },
    ...
]
```

#### Update Stock (Automatic on Sale)
**Endpoint**: `POST /api/update-stock`

**Headers**:
```
Content-Type: application/json
Authorization: Session (staff login required)
```

**Request**:
```json
{
    "product_id": 1,
    "quantity": 2.5
}
```

**Response** (Success):
```json
{
    "success": true,
    "product_id": 1,
    "new_stock": 34.5
}
```

**Response** (Error - Insufficient Stock):
```json
{
    "success": false,
    "message": "Insufficient stock"
}
```

---

## Admin API Endpoints

### Get All Products (Admin)
**Endpoint**: `GET /api/admin/products`

**Headers**:
```
Authorization: Session (admin login required)
```

**Response**:
```json
[
    {
        "id": 1,
        "name": "Tomato",
        "category": "Vegetables",
        "price": 30,
        "stock": 37.0,
        "image": "https://...",
        "unit": "kg"
    },
    ...
]
```

### Create Product
**Endpoint**: `POST /api/admin/product`

**Headers**:
```
Content-Type: application/json
Authorization: Session (admin login required)
```

**Request**:
```json
{
    "name": "Apple",
    "category": "Fruits",
    "price": 120,
    "stock": 25,
    "unit": "kg",
    "image": "https://..."
}
```

**Response** (Success):
```json
{
    "success": true,
    "product": {
        "id": 108,
        "name": "Apple",
        "category": "Fruits",
        "price": 120,
        "stock": 25,
        "unit": "kg",
        "image": "https://..."
    }
}
```

**Response** (Error - Missing Fields):
```json
{
    "success": false,
    "message": "Missing required fields"
}
```

### Update Product
**Endpoint**: `PUT /api/admin/product/<product_id>`

**Headers**:
```
Content-Type: application/json
Authorization: Session (admin login required)
```

**Request**:
```json
{
    "name": "Fresh Apple",
    "category": "Fruits",
    "price": 125,
    "stock": 20,
    "unit": "kg",
    "image": "https://..."
}
```

**Response** (Success):
```json
{
    "success": true,
    "product": {
        "id": 108,
        "name": "Fresh Apple",
        "category": "Fruits",
        "price": 125,
        "stock": 20,
        "unit": "kg",
        "image": "https://..."
    }
}
```

**Response** (Error - Not Found):
```json
{
    "success": false,
    "message": "Product not found"
}
```

### Delete Product
**Endpoint**: `DELETE /api/admin/product/<product_id>`

**Headers**:
```
Authorization: Session (admin login required)
```

**Response** (Success):
```json
{
    "success": true,
    "message": "Product deleted successfully"
}
```

### Update Product Stock
**Endpoint**: `PUT /api/admin/stock/<product_id>`

**Headers**:
```
Content-Type: application/json
Authorization: Session (admin login required)
```

**Request**:
```json
{
    "stock": 50
}
```

**Response** (Success):
```json
{
    "success": true,
    "product": {
        "id": 1,
        "name": "Tomato",
        "category": "Vegetables",
        "price": 30,
        "stock": 50,
        "image": "https://...",
        "unit": "kg"
    }
}
```

---

## Payment API

### Process Payment
**Endpoint**: `POST /payment`

**Headers**:
```
Content-Type: application/json
Authorization: Session (staff login required)
```

**Request**:
```json
{
    "cart": [
        {
            "id": 1,
            "name": "Tomato",
            "category": "Vegetables",
            "price": 30,
            "quantity": 2,
            "unit": "kg",
            "image": "https://..."
        }
    ],
    "payment_method": "Cash"
}
```

**Response** (Success):
```json
{
    "success": true,
    "bill_id": "20260217_135447",
    "subtotal": 60,
    "gst": 3,
    "total": 63,
    "payment_method": "Cash",
    "items": [...],
    "category_summary": {
        "Vegetables": {
            "items": [...],
            "subtotal": 60
        }
    }
}
```

**Response** (Error):
```json
{
    "success": false,
    "message": "Error processing payment"
}
```

---

## HTTP Status Codes

| Code | Meaning |
|------|---------|
| 200 | OK - Request successful |
| 201 | Created - Resource created |
| 400 | Bad Request - Invalid parameters |
| 401 | Unauthorized - Login required or invalid credentials |
| 404 | Not Found - Resource not found |
| 500 | Internal Server Error |

---

## Data Structures

### Product Object
```json
{
    "id": 1,
    "name": "Product Name",
    "category": "Category Name",
    "price": 100,
    "stock": 50.0,
    "unit": "kg|liter|piece",
    "image": "https://image-url"
}
```

### Cart Item Object
```json
{
    "id": 1,
    "name": "Product Name",
    "category": "Category Name",
    "price": 100,
    "quantity": 2.5,
    "unit": "kg",
    "image": "https://image-url"
}
```

### Bill Object (stored in JSON)
```json
{
    "timestamp": "2026-02-17T10:30:45.123456",
    "staff": "staff1",
    "items": [
        {
            "id": 1,
            "name": "Tomato",
            "category": "Vegetables",
            "price": 30,
            "quantity": 2,
            "unit": "kg",
            "image": "https://..."
        }
    ],
    "category_summary": {
        "Vegetables": {
            "items": [...],
            "subtotal": 60
        }
    },
    "subtotal": 60,
    "gst": 3,
    "total": 63,
    "payment_method": "Cash"
}
```

---

## Error Handling

### Common Errors

**Insufficient Stock**
```json
{
    "success": false,
    "message": "Insufficient stock"
}
```

**Product Not Found**
```json
{
    "success": false,
    "message": "Product not found"
}
```

**Invalid Credentials**
```json
{
    "success": false,
    "message": "Invalid credentials"
}
```

**Missing Fields**
```json
{
    "success": false,
    "message": "Missing required fields"
}
```

---

## Request Examples (cURL)

### Login as Staff
```bash
curl -X POST http://localhost:5000/login \
  -H "Content-Type: application/json" \
  -d '{"staff_name": "staff1", "password": "1234"}' \
  -c cookies.txt
```

### Get Products
```bash
curl http://localhost:5000/api/products \
  -b cookies.txt
```

### Get Vegetables Only
```bash
curl http://localhost:5000/api/products/category/Vegetables \
  -b cookies.txt
```

### Update Stock
```bash
curl -X POST http://localhost:5000/api/update-stock \
  -H "Content-Type: application/json" \
  -b cookies.txt \
  -d '{"product_id": 1, "quantity": 2.5}'
```

### Admin Login
```bash
curl -X POST http://localhost:5000/admin-login \
  -H "Content-Type: application/json" \
  -d '{"admin_name": "admin", "password": "admin123"}' \
  -c admin_cookies.txt
```

### Add Product
```bash
curl -X POST http://localhost:5000/api/admin/product \
  -H "Content-Type: application/json" \
  -b admin_cookies.txt \
  -d '{
    "name": "Carrot",
    "category": "Vegetables",
    "price": 50,
    "stock": 30,
    "unit": "kg",
    "image": "https://..."
  }'
```

### Process Payment
```bash
curl -X POST http://localhost:5000/payment \
  -H "Content-Type: application/json" \
  -b cookies.txt \
  -d '{
    "cart": [
      {
        "id": 1,
        "name": "Tomato",
        "category": "Vegetables",
        "price": 30,
        "quantity": 2,
        "unit": "kg",
        "image": "https://..."
      }
    ],
    "payment_method": "Cash"
  }'
```

---

## Rate Limits & Quotas

Currently **no rate limiting** is implemented. For production:
- Consider limiting requests per user
- Implement session timeouts
- Add API key authentication

---

## WebSocket & Real-Time (Future)

Not currently implemented. Could be added for:
- Real-time inventory updates
- Live sales notifications
- Admin alerts for low stock

---

## API Versioning

Current version: **v1.0**

Future versions may include:
- `/api/v2/...` endpoints
- Backward compatibility maintained
- Feature enhancements

---

## Authentication & Security

### Current Implementation
- Session-based authentication (Flask sessions)
- Stored in server memory
- Requires valid login credentials
- Logout clears session

### For Production
- Use HTTPS only
- Implement token-based auth (JWT)
- Add CORS headers
- Rate limiting
- Input validation
- SQL injection protection (already using JSON, but relevant if upgrading to DB)

---

## Testing the API

### Using Postman

1. **Create Environment Variables**:
   - `base_url`: `http://localhost:5000`

2. **Login Request**:
   - Method: POST
   - URL: `{{base_url}}/login`
   - Body: `{"staff_name": "staff1", "password": "1234"}`

3. **Get Products**:
   - Method: GET
   - URL: `{{base_url}}/api/products`
   - (Send login request first to set cookies)

---

## Support & Troubleshooting

### Check Server Status
```bash
curl http://localhost:5000/
```

### Debug Mode
Enable Flask debug mode in `app.py`:
```python
app.run(debug=True)
```

### Check Session
Cookies are stored in browser. Clear with:
```bash
# Clear all cookies
# In browser: Settings → Clear Browsing Data → Cookies
```

---

## Changelog

### v2.0 (Current)
- Added category field to products
- Added category filter API
- Added admin CRUD endpoints
- Added admin authentication
- Enhanced payment with category summary
- Added stock update endpoint

### v1.0 (Previous)
- Basic billing functionality
- Product management via JSON
- Cash/UPI/Card payment methods
- Receipt generation

---

**Last Updated**: February 17, 2026
**Created for**: Supermarket Billing & Inventory Management System v2.0