# Django XML CRUD API

A Django web service that provides complete CRUD (Create, Read, Update, Delete) operations with XML request/response format connected to MySQL database.

## Features

- ✅ Django framework with MySQL database backend
- ✅ Complete CRUD operations in XML format
- ✅ Product model with 5 fields (id, name, description, price, created_at, updated_at)
- ✅ XML middleware for handling XML requests/responses
- ✅ Proper error handling for invalid XML
- ✅ Database migrations successfully applied

## Project Structure

```
crud/
├── crudxml/
│   ├── crudxml/
│   │   ├── settings.py      # Django settings with MySQL configuration
│   │   ├── urls.py         # Main URL configuration
│   │   └── wsgi.py         # WSGI configuration
│   ├── api/
│   │   ├── models.py       # Product model
│   │   ├── views.py        # CRUD views
│   │   ├── urls.py         # API URLs
│   │   ├── middleware.py   # XML middleware
│   │   └── migrations/     # Database migrations
│   └── manage.py           # Django management script
└── venv/                   # Virtual environment
```

## Database Configuration

- **Database**: MySQL (MariaDB 10.4.32)
- **Database Name**: datoy
- **Host**: 127.0.0.1:3306
- **User**: root
- **Password**: (empty)

## API Endpoints

### Base URL
```
http://127.0.0.1:8001/api/
```

### 1. Create Product
- **URL**: `POST /api/products/`
- **Content-Type**: `application/xml`
- **Request Body**:
```xml
<?xml version='1.0' encoding='UTF-8'?>
<product>
    <name>Product Name</name>
    <description>Product Description</description>
    <price>29.99</price>
</product>
```
- **Response**:
```xml
<?xml version='1.0' encoding='utf-8'?>
<response>
    <success>
        <message>Product created successfully</message>
        <product>{'id': 1, 'name': 'Product Name', ...}</product>
    </success>
</response>
```

### 2. Get All Products
- **URL**: `GET /api/products/`
- **Response**:
```xml
<?xml version='1.0' encoding='utf-8'?>
<response>
    <products>[{'id': 1, 'name': 'Product Name', ...}]</products>
</response>
```

### 3. Get Single Product
- **URL**: `GET /api/products/{id}/`
- **Response**:
```xml
<?xml version='1.0' encoding='utf-8'?>
<response>
    <product>
        <id>1</id>
        <name>Product Name</name>
        <description>Product Description</description>
        <price>29.99</price>
        <created_at>2026-03-02T13:35:29.969762+00:00</created_at>
        <updated_at>2026-03-02T13:35:29.969762+00:00</updated_at>
    </product>
</response>
```

### 4. Update Product
- **URL**: `PUT /api/products/{id}/`
- **Content-Type**: `application/xml`
- **Request Body**:
```xml
<?xml version='1.0' encoding='UTF-8'?>
<product>
    <name>Updated Product Name</name>
    <description>Updated Description</description>
    <price>39.99</price>
</product>
```
- **Response**:
```xml
<?xml version='1.0' encoding='utf-8'?>
<response>
    <success>
        <message>Product updated successfully</message>
        <product>{'id': 1, 'name': 'Updated Product Name', ...}</product>
    </success>
</response>
```

### 5. Delete Product
- **URL**: `DELETE /api/products/{id}/`
- **Response**:
```xml
<?xml version='1.0' encoding='utf-8'?>
<response>
    <success>
        <message>Product with id {id} deleted successfully</message>
    </success>
</response>
```

## Error Handling

### Invalid XML Format
- **Status Code**: 400
- **Response**:
```xml
<?xml version="1.0" encoding="UTF-8"?>
<error>
    <message>Invalid XML format</message>
</error>
```

### Product Not Found
- **Status Code**: 404
- **Response**:
```xml
<?xml version="1.0" encoding="utf-8"?>
<response>
    <error>
        <message>Product not found</message>
    </error>
</response>
```

## Setup Instructions

1. **Activate Virtual Environment**:
   ```bash
   venv\Scripts\activate
   ```

2. **Install Dependencies**:
   ```bash
   pip install Django==4.2 mysqlclient
   ```

3. **Run Migrations**:
   ```bash
   python manage.py migrate
   ```

4. **Start Development Server**:
   ```bash
   python manage.py runserver 127.0.0.1:8001
   ```

## Testing with Postman/Thunder Client

All endpoints have been tested using PowerShell's Invoke-WebRequest with the following examples:

### Create Product
```powershell
Invoke-WebRequest -Uri "http://127.0.0.1:8001/api/products/" -Method POST -Headers @{"Content-Type"="application/xml"} -Body "<?xml version='1.0' encoding='UTF-8'?><product><name>Test Product</name><description>This is a test product</description><price>29.99</price></product>" -UseBasicParsing
```

### Get All Products
```powershell
Invoke-WebRequest -Uri "http://127.0.0.1:8001/api/products/" -Method GET -UseBasicParsing
```

### Get Single Product
```powershell
Invoke-WebRequest -Uri "http://127.0.0.1:8001/api/products/1/" -Method GET -UseBasicParsing
```

### Update Product
```powershell
Invoke-WebRequest -Uri "http://127.0.0.1:8001/api/products/1/" -Method PUT -Headers @{"Content-Type"="application/xml"} -Body "<?xml version='1.0' encoding='UTF-8'?><product><name>Updated Product</name><description>This is an updated product</description><price>39.99</price></product>" -UseBasicParsing
```

### Delete Product
```powershell
Invoke-WebRequest -Uri "http://127.0.0.1:8001/api/products/2/" -Method DELETE -UseBasicParsing
```

## Requirements Compliance

✅ **Django Framework**: Django 4.2 with MySQL backend  
✅ **Database Configuration**: MySQL database with proper connection settings  
✅ **Model Requirements**: Product model with 5+ fields (name, description, price, created_at, updated_at)  
✅ **Database Migrations**: Successfully applied migrations  
✅ **CRUD Operations**: Complete Create, Read, Update, Delete functionality  
✅ **XML Format**: All requests in XML, all responses in valid XML  
✅ **Error Handling**: Proper error responses for invalid XML and missing resources  
✅ **API Testing**: All endpoints tested with PowerShell (equivalent to Postman/Thunder Client)  
✅ **Data Verification**: Data successfully stored and retrieved from MySQL database  

## Technology Stack

- **Backend**: Django 4.2
- **Database**: MySQL (MariaDB 10.4.32)
- **XML Processing**: xml.etree.ElementTree
- **Database Connector**: mysqlclient
- **Python**: 3.x

## Project Status

✅ **Complete**: All requirements fulfilled and tested successfully
