# Quick Start Guide

Welcome to Fresh Grocery! Get started in 5 minutes.

## First Time Setup

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Setup Database
```bash
python manage.py migrate
```

### 3. Create Admin Account
```bash
python manage.py createsuperuser
```
Enter username, email, and password when prompted.

### 4. Load Sample Data
```bash
python manage.py load_sample_data
```
This creates:
- 8 Categories (Fruits & Vegetables, Dairy, Bakery, etc.)
- 8 Brands
- 30+ Products with various price ranges
- 6 Active Offers with discounts

### 5. Start Server
```bash
python manage.py runserver
```

### 6. Access the Application
- **Homepage**: http://127.0.0.1:8000
- **Admin Panel**: http://127.0.0.1:8000/admin
- **Offers Page**: http://127.0.0.1:8000/offers

## Sample Credentials (After Loading Sample Data)

You can register a new user account via the registration page, or use the admin panel with your superuser credentials.

## Test the Features

### Browse & Shop
1. Visit the homepage to see featured products and categories
2. Click on any category to browse products
3. Search for products using the search bar
4. View special offers on the Offers page

### Shopping Experience
1. Register a new account or login
2. Browse products and add them to your cart
3. Notice that products with active offers show discounted prices
4. View your cart to see the total savings
5. Proceed to checkout to place an order

### Admin Features
1. Login to admin panel: http://127.0.0.1:8000/admin
2. Manage Products, Categories, and Offers
3. View customer orders
4. Update order statuses

## Key Features to Try

### 🎯 Offers System
- Check out the Featured Offers on the homepage
- Visit the Offers page to see all active deals
- Products with active offers show:
  - Discounted price in green
  - Original price struck through
  - Badge showing "Special Offer"
  - Savings amount

### 🛒 Cart Functionality
- Add multiple products to cart
- Update quantities
- Remove items
- See real-time price updates with offers applied

### 📦 Order Management
- Place a test order
- View order history
- Check order details with savings breakdown

## Sample Product Categories

After loading sample data, you'll have:
- **Fruits & Vegetables**: Tomatoes, Potatoes, Carrots, Broccoli
- **Dairy & Eggs**: Milk, Eggs, Yogurt, Cheese, Butter
- **Bakery**: Bread, Cake
- **Beverages**: Juices, Tea
- **Snacks**: Chips, Cookies
- **Grocery**: Rice, Spices, Pulses
- **Organic Products**: Organic Honey, Flour

## Sample Offers

- **Fruits & Vegetables Sale**: 20% OFF (Featured)
- **Dairy Delight Offer**: 15% OFF (Featured)
- **Organic Products Discount**: ₹50 OFF (Featured)
- **Fresh Fish Friday**: ₹100 OFF (Featured)
- **Bakery Treat**: 10% OFF
- **Weekend Grocery Sale**: 15% OFF

## Next Steps

1. Explore all categories and products
2. Register and place a test order
3. Login to admin panel to manage products
4. Create custom offers and see them applied automatically
5. Customize products, categories, and offers as needed

## Common Issues

### Port Already in Use
If port 8000 is busy, use a different port:
```bash
python manage.py runserver 8001
```

### Database Locked
If you see database errors, ensure no other process is using SQLite. Close other terminals running manage.py commands.

### Sample Data Already Loaded
The `load_sample_data` command is idempotent - you can run it multiple times safely. It checks for existing data before creating new items.

## Need Help?

- Check the main README.md for detailed documentation
- Review the admin panel for management features
- Explore the templates in `templates/` directory
- Check models in `store/models.py`

Happy Shopping! 🛒✨


