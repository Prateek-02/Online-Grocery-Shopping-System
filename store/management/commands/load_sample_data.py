"""
Management command to populate the database with sample data
"""
from django.core.management.base import BaseCommand
from django.utils import timezone
from django.utils.text import slugify
from datetime import timedelta
from store.models import Category, Brand, Product, Offer


class Command(BaseCommand):
    help = 'Load sample data into the database'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('Starting to load sample data...'))
        
        # Create Categories
        categories_data = [
            {'name': 'Fruits & Vegetables', 'description': 'Fresh fruits and vegetables from local farms'},
            {'name': 'Dairy & Eggs', 'description': 'Fresh milk, cheese, yogurt and eggs'},
            {'name': 'Bakery', 'description': 'Fresh bread, cakes and pastries'},
            {'name': 'Beverages', 'description': 'Juices, soft drinks and more'},
            {'name': 'Snacks', 'description': 'Chips, cookies and other snacks'},
            {'name': 'Grocery', 'description': 'Rice, pulses, spices and more'},
            {'name': 'Organic Products', 'description': 'Organic and natural products'},
        ]
        
        categories = []
        for cat_data in categories_data:
            category, created = Category.objects.get_or_create(
                name=cat_data['name'],
                defaults={
                    'slug': slugify(cat_data['name']),
                    'description': cat_data['description'],
                    'is_active': True
                }
            )
            categories.append(category)
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created category: {category.name}'))
        
        # Create Brands
        brands_data = [
            'Nature Fresh', 'Amul', 'Farm Fresh', 'Organique', 'Healthy Choice',
            'Pure Harvest', 'Green Valley', 'Farm Pride'
        ]
        
        brands = []
        for brand_name in brands_data:
            brand, created = Brand.objects.get_or_create(
                name=brand_name,
                defaults={'slug': slugify(brand_name)}
            )
            brands.append(brand)
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created brand: {brand.name}'))
        
        # Create Products
        products_data = [
            # Fruits & Vegetables
            {'name': 'Fresh Tomatoes', 'category': 'Fruits & Vegetables', 'price': 45.00, 'unit': 'kg', 
             'description': 'Fresh, juicy tomatoes perfect for cooking and salads', 'stock': 100, 'featured': True},
            {'name': 'Fresh Potatoes', 'category': 'Fruits & Vegetables', 'price': 30.00, 'unit': 'kg',
             'description': 'Fresh potatoes for all your cooking needs', 'stock': 150},
            {'name': 'Carrots', 'category': 'Fruits & Vegetables', 'price': 50.00, 'unit': 'kg',
             'description': 'Fresh sweet carrots', 'stock': 80},
            {'name': 'Broccoli', 'category': 'Fruits & Vegetables', 'price': 80.00, 'unit': 'kg',
             'description': 'Fresh green broccoli florets', 'stock': 40, 'organic': True},
            {'name': 'Sweet Corn', 'category': 'Fruits & Vegetables', 'price': 55.00, 'unit': 'kg',
             'description': 'Fresh sweet corn', 'stock': 75, 'featured': True},
            {'name': 'Cucumber', 'category': 'Fruits & Vegetables', 'price': 30.00, 'unit': 'kg',
             'description': 'Fresh crispy cucumbers', 'stock': 90},
            {'name': 'Fresh Apples', 'category': 'Fruits & Vegetables', 'price': 120.00, 'unit': 'kg',
             'description': 'Fresh red apples', 'stock': 80, 'featured': True},
            {'name': 'Fresh Oranges', 'category': 'Fruits & Vegetables', 'price': 90.00, 'unit': 'kg',
             'description': 'Fresh juicy oranges', 'stock': 70},
            {'name': 'Capsicum', 'category': 'Fruits & Vegetables', 'price': 65.00, 'unit': 'kg',
             'description': 'Fresh colored capsicum', 'stock': 50},
            
            # Dairy & Eggs
            {'name': 'Fresh Milk', 'category': 'Dairy & Eggs', 'brand': 'Amul', 'price': 55.00, 'unit': 'litre',
             'description': 'Fresh whole milk', 'stock': 200, 'featured': True},
            {'name': 'Free Range Eggs', 'category': 'Dairy & Eggs', 'brand': 'Farm Fresh', 'price': 120.00, 'unit': 'dozen',
             'description': 'Farm fresh free range eggs', 'stock': 100, 'organic': True, 'featured': True},
            {'name': 'Greek Yogurt', 'category': 'Dairy & Eggs', 'brand': 'Amul', 'price': 150.00, 'unit': '500g',
             'description': 'Creamy Greek yogurt', 'stock': 60, 'featured': True},
            {'name': 'Fresh Cheese', 'category': 'Dairy & Eggs', 'brand': 'Amul', 'price': 250.00, 'unit': '500g',
             'description': 'Fresh mozzarella cheese', 'stock': 40},
            {'name': 'Butter', 'category': 'Dairy & Eggs', 'brand': 'Amul', 'price': 90.00, 'unit': '500g',
             'description': 'Creamy butter', 'stock': 80},
            {'name': 'Paneer', 'category': 'Dairy & Eggs', 'brand': 'Amul', 'price': 280.00, 'unit': '500g',
             'description': 'Fresh cottage cheese', 'stock': 50, 'featured': True},
            {'name': 'Fresh Cream', 'category': 'Dairy & Eggs', 'brand': 'Amul', 'price': 75.00, 'unit': '200ml',
             'description': 'Fresh whipping cream', 'stock': 40},
            {'name': 'Sour Cream', 'category': 'Dairy & Eggs', 'brand': 'Amul', 'price': 85.00, 'unit': '200g',
             'description': 'Fresh sour cream', 'stock': 35},
            {'name': 'Condensed Milk', 'category': 'Dairy & Eggs', 'brand': 'Amul', 'price': 55.00, 'unit': 'can',
             'description': 'Sweetened condensed milk', 'stock': 100},
            
            # Bakery
            {'name': 'White Bread', 'category': 'Bakery', 'brand': 'Nature Fresh', 'price': 40.00, 'unit': 'loaf',
             'description': 'Fresh white bread', 'stock': 100, 'featured': True},
            {'name': 'Whole Wheat Bread', 'category': 'Bakery', 'brand': 'Nature Fresh', 'price': 45.00, 'unit': 'loaf',
             'description': 'Healthy whole wheat bread', 'stock': 80},
            {'name': 'Chocolate Cake', 'category': 'Bakery', 'price': 350.00, 'unit': 'piece',
             'description': 'Delicious chocolate cake', 'stock': 15, 'featured': True},
            {'name': 'Butter Croissant', 'category': 'Bakery', 'price': 45.00, 'unit': 'piece',
             'description': 'Fresh butter croissants', 'stock': 50, 'featured': True},
            {'name': 'Blueberry Muffin', 'category': 'Bakery', 'price': 35.00, 'unit': 'piece',
             'description': 'Delicious blueberry muffins', 'stock': 60},
            {'name': 'Bagels', 'category': 'Bakery', 'price': 60.00, 'unit': 'pack of 4',
             'description': 'Fresh sesame bagels', 'stock': 40},
            {'name': 'Donuts', 'category': 'Bakery', 'price': 200.00, 'unit': 'pack of 6',
             'description': 'Assorted glazed donuts', 'stock': 30},
            {'name': 'Pretzels', 'category': 'Bakery', 'price': 120.00, 'unit': 'pack',
             'description': 'Crispy salted pretzels', 'stock': 70},
            
            # Beverages
            {'name': 'Orange Juice', 'category': 'Beverages', 'brand': 'Pure Harvest', 'price': 80.00, 'unit': 'litre',
             'description': 'Fresh orange juice', 'stock': 70, 'organic': True},
            {'name': 'Apple Juice', 'category': 'Beverages', 'brand': 'Pure Harvest', 'price': 85.00, 'unit': 'litre',
             'description': 'Fresh apple juice', 'stock': 60},
            {'name': 'Green Tea', 'category': 'Beverages', 'brand': 'Healthy Choice', 'price': 120.00, 'unit': '100g',
             'description': 'Organic green tea', 'stock': 100, 'organic': True},
            {'name': 'Coconut Water', 'category': 'Beverages', 'brand': 'Pure Harvest', 'price': 100.00, 'unit': 'litre',
             'description': 'Fresh natural coconut water', 'stock': 80, 'organic': True, 'featured': True},
            {'name': 'Sparkling Water', 'category': 'Beverages', 'price': 45.00, 'unit': 'litre',
             'description': 'Premium sparkling water', 'stock': 150},
            {'name': 'Black Tea', 'category': 'Beverages', 'brand': 'Healthy Choice', 'price': 90.00, 'unit': '100g',
             'description': 'Premium black tea', 'stock': 120},
            {'name': 'Energy Drink', 'category': 'Beverages', 'price': 60.00, 'unit': 'can',
             'description': 'Refreshing energy drink', 'stock': 100},
            {'name': 'Lemonade', 'category': 'Beverages', 'brand': 'Pure Harvest', 'price': 75.00, 'unit': 'litre',
             'description': 'Fresh lemonade', 'stock': 90, 'featured': True},
            
            # Snacks
            {'name': 'Potato Chips', 'category': 'Snacks', 'price': 35.00, 'unit': 'pack',
             'description': 'Crispy potato chips', 'stock': 200},
            {'name': 'Cookies', 'category': 'Snacks', 'price': 80.00, 'unit': 'pack',
             'description': 'Delicious cookies', 'stock': 150, 'featured': True},
            {'name': 'Nacho Chips', 'category': 'Snacks', 'price': 60.00, 'unit': 'pack',
             'description': 'Corn nacho chips with cheese flavor', 'stock': 180},
            {'name': 'Salted Peanuts', 'category': 'Snacks', 'price': 50.00, 'unit': '200g',
             'description': 'Roasted salted peanuts', 'stock': 140},
            {'name': 'Trail Mix', 'category': 'Snacks', 'price': 120.00, 'unit': '200g',
             'description': 'Healthy nuts and dried fruits mix', 'stock': 90, 'featured': True},
            {'name': 'Popcorn', 'category': 'Snacks', 'price': 45.00, 'unit': 'pack',
             'description': 'Microwave butter popcorn', 'stock': 160},
            {'name': 'Masala Makhana', 'category': 'Snacks', 'price': 130.00, 'unit': '100g',
             'description': 'Roasted foxnuts with masala', 'stock': 70, 'organic': True},
            
            # Grocery
            {'name': 'Basmati Rice', 'category': 'Grocery', 'brand': 'Pure Harvest', 'price': 150.00, 'unit': 'kg',
             'description': 'Premium basmati rice', 'stock': 300, 'featured': True},
            {'name': 'Turmeric Powder', 'category': 'Grocery', 'price': 120.00, 'unit': '500g',
             'description': 'Pure turmeric powder', 'stock': 100},
            {'name': 'Toor Dal', 'category': 'Grocery', 'price': 140.00, 'unit': 'kg',
             'description': 'Split pigeon peas', 'stock': 200},
            {'name': 'Wheat Flour (Atta)', 'category': 'Grocery', 'price': 60.00, 'unit': 'kg',
             'description': 'Chakki fresh whole wheat flour', 'stock': 400},
            {'name': 'Sugar', 'category': 'Grocery', 'price': 50.00, 'unit': 'kg',
             'description': 'Refined granulated sugar', 'stock': 500},
            {'name': 'Iodized Salt', 'category': 'Grocery', 'price': 20.00, 'unit': '1kg',
             'description': 'Iodized table salt', 'stock': 600},
            {'name': 'Red Chilli Powder', 'category': 'Grocery', 'price': 110.00, 'unit': '200g',
             'description': 'Hot red chilli powder', 'stock': 150},
            {'name': 'Sunflower Oil', 'category': 'Grocery', 'price': 150.00, 'unit': '1L',
             'description': 'Refined sunflower cooking oil', 'stock': 250},
            {'name': 'Mustard Oil', 'category': 'Grocery', 'price': 180.00, 'unit': '1L',
             'description': 'Cold-pressed mustard oil', 'stock': 180},
            {'name': 'Poha (Flattened Rice)', 'category': 'Grocery', 'price': 70.00, 'unit': '500g',
             'description': 'Medium thick poha', 'stock': 220},
            
            # Organic Products
            {'name': 'Organic Honey', 'category': 'Organic Products', 'brand': 'Organique', 'price': 500.00, 'unit': '500g',
             'description': 'Pure organic honey', 'stock': 50, 'organic': True, 'featured': True},
            {'name': 'Organic Wheat Flour', 'category': 'Organic Products', 'brand': 'Organique', 'price': 60.00, 'unit': 'kg',
             'description': 'Organic wheat flour', 'stock': 150, 'organic': True},
            {'name': 'Organic Brown Rice', 'category': 'Organic Products', 'price': 180.00, 'unit': 'kg',
             'description': 'Certified organic brown rice', 'stock': 120, 'organic': True},
            {'name': 'Organic Quinoa', 'category': 'Organic Products', 'price': 450.00, 'unit': '500g',
             'description': 'High-protein organic quinoa', 'stock': 60, 'organic': True, 'featured': True},
            {'name': 'Organic Chickpeas', 'category': 'Organic Products', 'price': 160.00, 'unit': 'kg',
             'description': 'Organic kabuli chana', 'stock': 140, 'organic': True},
            {'name': 'Organic Turmeric Powder', 'category': 'Organic Products', 'price': 160.00, 'unit': '200g',
             'description': 'Single-origin organic turmeric', 'stock': 90, 'organic': True},
        ]
        
        for prod_data in products_data:
            category = next((c for c in categories if c.name == prod_data['category']), None)
            brand = next((b for b in brands if b.name == prod_data.get('brand')), None) if prod_data.get('brand') else None
            
            product, created = Product.objects.get_or_create(
                name=prod_data['name'],
                defaults={
                    'slug': slugify(prod_data['name']),
                    'description': prod_data['description'],
                    'category': category,
                    'brand': brand,
                    'price': prod_data['price'],
                    'unit': prod_data['unit'],
                    'stock_quantity': prod_data['stock'],
                    'is_featured': prod_data.get('featured', False),
                    'is_organic': prod_data.get('organic', False),
                    'is_active': True
                }
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created product: {product.name}'))
        
        # Create Offers
        now = timezone.now()
        
        offers_data = [
            {
                'name': 'Fruits & Vegetables Sale',
                'description': 'Get 20% off on all fresh fruits and vegetables',
                'discount_type': 'percentage',
                'discount_percentage': 20,
                'categories': ['Fruits & Vegetables'],
                'valid_from': now - timedelta(days=1),
                'valid_to': now + timedelta(days=7),
                'is_featured': True,
            },
            {
                'name': 'Dairy Delight Offer',
                'description': 'Special offer on dairy products',
                'discount_type': 'percentage',
                'discount_percentage': 15,
                'categories': ['Dairy & Eggs'],
                'valid_from': now - timedelta(days=2),
                'valid_to': now + timedelta(days=10),
                'is_featured': True,
            },
            {
                'name': 'Organic Products Discount',
                'description': 'Save ₹50 on all organic products',
                'discount_type': 'fixed',
                'discount_amount': 50,
                'categories': ['Organic Products'],
                'valid_from': now,
                'valid_to': now + timedelta(days=14),
                'is_featured': True,
            },
            {
                'name': 'Bakery Treat',
                'description': '10% off on all bakery items',
                'discount_type': 'percentage',
                'discount_percentage': 10,
                'categories': ['Bakery'],
                'valid_from': now,
                'valid_to': now + timedelta(days=5),
                'is_featured': False,
            },
            {
                'name': 'Weekend Grocery Sale',
                'description': '15% off on grocery essentials',
                'discount_type': 'percentage',
                'discount_percentage': 15,
                'categories': ['Grocery'],
                'valid_from': now - timedelta(days=3),
                'valid_to': now + timedelta(days=4),
                'is_featured': False,
            },
        ]
        
        for offer_data in offers_data:
            # Get products for this offer
            category_names = offer_data['categories']
            category_objs = [c for c in categories if c.name in category_names]
            
            offer, created = Offer.objects.get_or_create(
                name=offer_data['name'],
                defaults={
                    'description': offer_data['description'],
                    'discount_type': offer_data['discount_type'],
                    'discount_percentage': offer_data.get('discount_percentage', 0),
                    'discount_amount': offer_data.get('discount_amount', 0),
                    'valid_from': offer_data['valid_from'],
                    'valid_to': offer_data['valid_to'],
                    'is_active': True,
                    'is_featured': offer_data['is_featured'],
                    'minimum_purchase': 0,
                }
            )
            
            if created:
                # Add categories to offer
                offer.categories.set(category_objs)
                self.stdout.write(self.style.SUCCESS(f'Created offer: {offer.name}'))
        
        self.stdout.write(self.style.SUCCESS('\nSample data loaded successfully!'))
        self.stdout.write(self.style.SUCCESS('\nYou can now:'))
        self.stdout.write(self.style.SUCCESS('  1. Visit http://127.0.0.1:8000 to browse products'))
        self.stdout.write(self.style.SUCCESS('  2. Check out the offers at http://127.0.0.1:8000/offers'))
        self.stdout.write(self.style.SUCCESS('  3. Create an account and start shopping!'))

