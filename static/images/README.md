# Product Images Guide

## How to Add Product Images

1. **Image Naming Convention:**
   - Use the product's **slug** as the filename
   - Product slug can be found in Django admin or in the database
   - Example: If product slug is `fresh-tomatoes`, name the image `fresh-tomatoes.jpg`

2. **Supported Image Formats:**
   - `.jpg` (preferred)
   - `.png`
   - `.jpeg`
   - `.webp`

3. **Image Requirements:**
   - Recommended size: 600x400px or larger
   - Aspect ratio: 3:2 or 4:3 works best
   - File size: Keep under 2MB for faster loading
   - Format: JPG for photos, PNG for graphics with transparency

4. **How It Works:**
   - The system will automatically look for images matching the product slug
   - It tries formats in this order: `.jpg` → `.png` → `.jpeg` → `.webp`
   - If no image is found, it falls back to `default-product.jpg`

5. **Example:**
   ```
   Product Name: "Fresh Tomatoes"
   Product Slug: "fresh-tomatoes"
   Image File: "fresh-tomatoes.jpg"
   ```

6. **Default Image:**
   - If a product doesn't have an image, create `default-product.jpg` in this folder
   - This will be used as a fallback for all products without images

## File Structure

```
static/
└── images/
    ├── fresh-tomatoes.jpg
    ├── organic-milk.jpg
    ├── whole-wheat-bread.jpg
    ├── default-product.jpg
    └── ...
```

## Tips

- Use descriptive, lowercase filenames matching product slugs
- Optimize images before uploading (use tools like TinyPNG or ImageOptim)
- Keep consistent image dimensions for a uniform look
- Use high-quality images for better user experience

