# Fresh Grocery - Online Grocery Shopping System

A modern, feature-rich online grocery shopping platform built with Django. This system provides personalized deals, competitive offers, and an intuitive shopping experience for customers.

## Features

### 🛒 Core Features
- **Product Catalog**: Browse products by categories with detailed information
- **Shopping Cart**: Session-based cart with real-time price updates
- **Order Management**: Complete order lifecycle from checkout to delivery
- **User Authentication**: Secure registration, login, and profile management

### 🎯 Offers & Deals
- **Dynamic Offers**: Percentage-based or fixed-amount discounts
- **Featured Offers**: Highlight special deals on homepage
- **Category Offers**: Apply discounts to entire product categories
- **Product-Specific Offers**: Targeted discounts on individual products
- **Offer Validation**: Time-based and usage-limit validation
- **Real-time Price Updates**: Automatic price calculation with active offers

### 💰 Product Features
- **Stock Management**: Real-time inventory tracking
- **Multiple Units**: Support for kg, g, L, pieces, etc.
- **Organic Products**: Special labeling for organic items
- **Featured Products**: Highlight best sellers
- **Brand Management**: Organize products by brands

### 🎨 User Experience
- **Responsive Design**: Mobile-friendly interface
- **Search Functionality**: Find products by name, description, or category
- **Category Filtering**: Easy navigation by product categories
- **Secure Checkout**: Protected payment flow
- **Order History**: View past orders and status

## Technology Stack

- **Backend**: Django 4.2+
- **Database**: SQLite (development)
- **Frontend**: Bootstrap 5.3
- **Icons**: Font Awesome 6.4
- **Fonts**: Google Fonts (Poppins)

## Installation

### Prerequisites
- Python 3.8+
- pip

### Setup Steps

1. **Clone the repository**:
```bash
git clone <repository-url>
cd Online-Grocery-Shopping-System
```

2. **Create a virtual environment**:
```bash
python -m venv venv

# On Windows
venv\Scripts\activate

# On Linux/Mac
source venv/bin/activate
```

3. **Install dependencies**:
```bash
pip install -r requirements.txt
```

4. **Run migrations**:
```bash
python manage.py makemigrations
python manage.py migrate
```

5. **Create a superuser**:
```bash
python manage.py createsuperuser
```

6. **Load sample data**:
```bash
python manage.py load_sample_data
```

7. **Run the development server**:
```bash
python manage.py runserver
```

8. **Access the application**:
   - Website: http://127.0.0.1:8000
   - Admin Panel: http://127.0.0.1:8000/admin

## Project Structure

```
Online-Grocery-Shopping-System/
├── accounts/           # User authentication app
├── store/             # Main store app
│   ├── models.py      # Product, Category, Offer, Cart, Order models
│   ├── views.py       # Store views
│   ├── urls.py        # URL routing
│   ├── cart.py        # Shopping cart utilities
│   └── admin.py       # Admin configurations
├── grocery_store/     # Project settings
│   ├── settings.py    # Django settings
│   └── urls.py        # Main URL configuration
├── templates/         # HTML templates
│   ├── base.html      # Base template
│   ├── store/         # Store templates
│   └── accounts/      # Authentication templates
├── static/            # Static files (CSS, JS, images)
│   ├── css/
│   ├── js/
│   └── images/
├── media/             # User-uploaded media files
└── requirements.txt   # Python dependencies
```

## Admin Features

The Django admin panel provides comprehensive management tools:

### Product Management
- Add, edit, and manage products
- Set categories, brands, and pricing
- Upload product images
- Control stock quantities
- Feature products on homepage

### Category Management
- Create and organize product categories
- Upload category images
- Enable/disable categories

### Offer Management
- Create discount offers (percentage or fixed amount)
- Set valid date ranges
- Apply to products or categories
- Monitor offer usage
- Feature offers on homepage

### Order Management
- View all customer orders
- Update order status
- Track order details
- Monitor discounts applied

## Usage Guide

### For Store Administrators

1. **Adding Products**:
   - Navigate to Admin Panel > Products
   - Click "Add Product"
   - Fill in product details (name, category, price, stock, etc.)
   - Upload product image
   - Save

2. **Creating Offers**:
   - Navigate to Admin Panel > Offers
   - Click "Add Offer"
   - Select discount type (percentage or fixed amount)
   - Set discount value
   - Choose products or categories
   - Set valid dates
   - Mark as featured if needed
   - Save

3. **Managing Orders**:
   - Navigate to Admin Panel > Orders
   - View order details
   - Update status: Pending → Processing → Shipped → Delivered

### For Customers

1. **Browse & Search**:
   - Browse products by category
   - Use search bar to find specific products
   - View featured offers on homepage

2. **Shop**:
   - Add products to cart
   - View cart with updated prices
   - Update quantities or remove items

3. **Checkout**:
   - Login or register
   - Proceed to checkout
   - Enter delivery information
   - Place order

4. **Track Orders**:
   - View order history
   - Check order status
   - View order details

## Key Models

### Product
- Name, description, price, stock
- Category and brand associations
- Image support
- Organic and featured flags

### Offer
- Discount type (percentage/fixed)
- Valid date range
- Product/category associations
- Usage limits
- Featured status

### Cart & CartItem
- Session-based storage
- Quantity management
- Automatic price calculation

### Order & OrderItem
- User association
- Status tracking
- Price snapshots
- Delivery information

## Future Enhancements

- [ ] Payment gateway integration
- [ ] Email notifications
- [ ] Product reviews and ratings
- [ ] Wishlist functionality
- [ ] Coupon codes
- [ ] Advanced filtering
- [ ] Recommendation engine
- [ ] Multi-address management
- [ ] Admin analytics dashboard
- [ ] Mobile app

## Contributing

Contributions are welcome! Please feel free to submit pull requests.

## License

This project is open source and available under the MIT License.

## Support

For support, please contact support@freshgrocery.com or open an issue in the repository.

## Acknowledgments

- Bootstrap team for the excellent UI framework
- Django Software Foundation for the robust web framework
- Font Awesome for comprehensive icons
- Google Fonts for beautiful typography

---

**Happy Shopping! 🛒✨**

