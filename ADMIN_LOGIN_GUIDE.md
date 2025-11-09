# Admin Panel Login Guide

## How to Access the Admin Panel

### Step 1: Create a Superuser Account

If you don't have an admin account yet, create one using this command:

```bash
python manage.py createsuperuser
```

You'll be prompted to enter:
- **Username**: Choose any username (e.g., `admin`, `yourname`)
- **Email address**: Your email (optional but recommended)
- **Password**: Choose a strong password (you'll need to enter it twice)

### Step 2: Start the Development Server

Make sure your Django server is running:

```bash
python manage.py runserver
```

### Step 3: Access the Admin Panel

1. Open your web browser
2. Go to: **http://127.0.0.1:8000/admin**
3. Enter your **username** and **password** that you created in Step 1
4. Click "Log in"

## What You Can Do in the Admin Panel

Once logged in, you can:

- **Manage Products**: Add, edit, delete products and upload images
- **Manage Categories**: Create and edit product categories
- **Manage Orders**: View orders and update their status
- **Manage Offers**: Create and manage discount offers
- **Manage Brands**: Add and edit product brands
- **View Users**: See registered users (but can't edit passwords)

## Quick Status Update

To update order status:
1. Go to **Orders** in the admin panel
2. Click on an order ID
3. Change the **Status** dropdown
4. Click **Save**

Or use bulk actions to update multiple orders at once!

