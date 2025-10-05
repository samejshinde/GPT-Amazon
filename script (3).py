# Create additional HTML pages that the anchor tags link to
# Create a products page
products_page = '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Products - Amazon</title>
    <link rel="stylesheet" href="enhanced-style.css">
</head>
<body>
    <header>
        <div class="navbar">
            <div class="nav-logo border">
                <div class="logo"></div>
            </div>
            <div class="nav-address border">
                <p class="add-first">Deliver to</p>
                <div class="add-icon">
                    <i class="fa-solid fa-location-dot"></i>
                    <p class="add-second">India</p>
                </div>
            </div>
            <div class="nav-search">
                <select class="search-select"><option>All</option></select>
                <input placeholder="Search Amazon" class="search-input">
                <div class="search-icon"><i class="fa-solid fa-magnifying-glass"></i></div>
            </div>
        </div>
        <nav class="main-nav">
            <a href="enhanced-index.html" class="nav-link">← Back to Home</a>
            <a href="#featured" class="nav-link">Featured Products</a>
            <a href="#bestsellers" class="nav-link">Best Sellers</a>
            <a href="offers.html" class="nav-link">Special Offers</a>
        </nav>
    </header>

    <main style="margin-top: 120px;">
        <section id="featured" class="shop-section">
            <h2 class="section-title">Featured Products</h2>
            <div class="shop-container">
                <div class="box bounce-hover">
                    <div class="box-content">
                        <h2>Premium Smartphone</h2>
                        <div class="box-img" style="background-image: url('box4_image.jpg');"></div>
                        <a href="#" class="shop-link">View Details - $899</a>
                    </div>
                </div>
                <div class="box bounce-hover">
                    <div class="box-content">
                        <h2>Wireless Headphones</h2>
                        <div class="box-img" style="background-image: url('box4_image.jpg');"></div>
                        <a href="#" class="shop-link">View Details - $199</a>
                    </div>
                </div>
                <div class="box bounce-hover">
                    <div class="box-content">
                        <h2>Gaming Laptop</h2>
                        <div class="box-img" style="background-image: url('box4_image.jpg');"></div>
                        <a href="#" class="shop-link">View Details - $1299</a>
                    </div>
                </div>
            </div>
        </section>

        <section id="bestsellers" class="featured-section">
            <h2 class="section-title">Best Sellers</h2>
            <div class="featured-grid">
                <div class="featured-item bounce-hover">
                    <h3>Smart Watch</h3>
                    <p>Track your fitness and stay connected</p>
                    <a href="#" class="cta-button">Buy Now - $299</a>
                </div>
                <div class="featured-item bounce-hover">
                    <h3>Bluetooth Speaker</h3>
                    <p>Premium sound quality for any occasion</p>
                    <a href="#" class="cta-button">Buy Now - $89</a>
                </div>
                <div class="featured-item bounce-hover">
                    <h3>Wireless Charger</h3>
                    <p>Fast and convenient charging solution</p>
                    <a href="#" class="cta-button">Buy Now - $45</a>
                </div>
            </div>
        </section>
    </main>
</body>
</html>'''

# Create an offers page
offers_page = '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Special Offers - Amazon</title>
    <link rel="stylesheet" href="enhanced-style.css">
</head>
<body>
    <header>
        <div class="navbar">
            <div class="nav-logo border">
                <div class="logo"></div>
            </div>
            <div class="nav-address border">
                <p class="add-first">Deliver to</p>
                <div class="add-icon">
                    <i class="fa-solid fa-location-dot"></i>
                    <p class="add-second">India</p>
                </div>
            </div>
            <div class="nav-search">
                <select class="search-select"><option>All</option></select>
                <input placeholder="Search Amazon" class="search-input">
                <div class="search-icon"><i class="fa-solid fa-magnifying-glass"></i></div>
            </div>
        </div>
        <nav class="main-nav">
            <a href="enhanced-index.html" class="nav-link">← Back to Home</a>
            <a href="#daily" class="nav-link">Daily Deals</a>
            <a href="#flash" class="nav-link">Flash Sales</a>
            <a href="products.html" class="nav-link">All Products</a>
        </nav>
    </header>

    <main style="margin-top: 120px;">
        <section class="hero-section">
            <div class="hero-msg">
                <h1 style="font-size: 3rem; margin-bottom: 20px;">🎉 Special Offers</h1>
                <p>Limited time deals and exclusive discounts just for you!</p>
            </div>
        </section>

        <section id="daily" class="shop-section">
            <h2 class="section-title">Today's Lightning Deals</h2>
            <div class="shop-container">
                <div class="box bounce-hover">
                    <div class="box-content">
                        <h2>Fashion Sale - 70% Off</h2>
                        <div class="box-img" style="background-image: url('box1_image.jpg');"></div>
                        <a href="#" class="shop-link">Shop Now - Limited Time!</a>
                    </div>
                </div>
                <div class="box bounce-hover">
                    <div class="box-content">
                        <h2>Beauty Products - 50% Off</h2>
                        <div class="box-img" style="background-image: url('box5_image.jpg');"></div>
                        <a href="#" class="shop-link">Grab Deal Now!</a>
                    </div>
                </div>
                <div class="box bounce-hover">
                    <div class="box-content">
                        <h2>Electronics - Up to 40% Off</h2>
                        <div class="box-img" style="background-image: url('box4_image.jpg');"></div>
                        <a href="#" class="shop-link">Save Big Today!</a>
                    </div>
                </div>
            </div>
        </section>

        <section id="flash" class="featured-section">
            <h2 class="section-title">⚡ Flash Sales</h2>
            <div class="featured-grid">
                <div class="featured-item bounce-hover">
                    <h3>24-Hour Flash Sale</h3>
                    <p>Massive discounts ending soon!</p>
                    <a href="#" class="cta-button">Shop Flash Sale</a>
                </div>
                <div class="featured-item bounce-hover">
                    <h3>Weekend Special</h3>
                    <p>Exclusive weekend-only deals</p>
                    <a href="#" class="cta-button">Weekend Deals</a>
                </div>
                <div class="featured-item bounce-hover">
                    <h3>Member Exclusive</h3>
                    <p>Special pricing for Prime members</p>
                    <a href="#" class="cta-button">Member Deals</a>
                </div>
            </div>
        </section>
    </main>
</body>
</html>'''

# Create a contact page
contact_page = '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Contact Us - Amazon</title>
    <link rel="stylesheet" href="enhanced-style.css">
</head>
<body>
    <header>
        <div class="navbar">
            <div class="nav-logo border">
                <div class="logo"></div>
            </div>
            <div class="nav-address border">
                <p class="add-first">Deliver to</p>
                <div class="add-icon">
                    <i class="fa-solid fa-location-dot"></i>
                    <p class="add-second">India</p>
                </div>
            </div>
            <div class="nav-search">
                <select class="search-select"><option>All</option></select>
                <input placeholder="Search Amazon" class="search-input">
                <div class="search-icon"><i class="fa-solid fa-magnifying-glass"></i></div>
            </div>
        </div>
        <nav class="main-nav">
            <a href="enhanced-index.html" class="nav-link">← Back to Home</a>
            <a href="#contact-form" class="nav-link">Contact Form</a>
            <a href="#support" class="nav-link">Support</a>
            <a href="products.html" class="nav-link">Products</a>
        </nav>
    </header>

    <main style="margin-top: 120px;">
        <section class="hero-section">
            <div class="hero-msg">
                <h1 style="font-size: 3rem; margin-bottom: 20px;">📞 Contact Us</h1>
                <p>We're here to help! Reach out to our customer support team.</p>
            </div>
        </section>

        <section id="contact-form" class="shop-section">
            <h2 class="section-title">Get in Touch</h2>
            <div style="max-width: 600px; margin: 0 auto;">
                <form class="contact-form" style="background: white; padding: 40px; border-radius: 20px; box-shadow: 0 10px 30px rgba(0,0,0,0.1);">
                    <div style="margin-bottom: 20px;">
                        <label style="display: block; margin-bottom: 5px; font-weight: bold;">Name:</label>
                        <input type="text" style="width: 100%; padding: 15px; border: 2px solid #ddd; border-radius: 10px; font-size: 1rem;">
                    </div>
                    <div style="margin-bottom: 20px;">
                        <label style="display: block; margin-bottom: 5px; font-weight: bold;">Email:</label>
                        <input type="email" style="width: 100%; padding: 15px; border: 2px solid #ddd; border-radius: 10px; font-size: 1rem;">
                    </div>
                    <div style="margin-bottom: 20px;">
                        <label style="display: block; margin-bottom: 5px; font-weight: bold;">Message:</label>
                        <textarea rows="5" style="width: 100%; padding: 15px; border: 2px solid #ddd; border-radius: 10px; font-size: 1rem; resize: vertical;"></textarea>
                    </div>
                    <button type="submit" class="cta-button" style="width: 100%; margin: 0;">Send Message</button>
                </form>
            </div>
        </section>

        <section id="support" class="featured-section">
            <h2 class="section-title">Customer Support</h2>
            <div class="featured-grid">
                <div class="featured-item bounce-hover">
                    <h3>📧 Email Support</h3>
                    <p>support@amazon.com</p>
                    <a href="mailto:support@amazon.com" class="cta-button">Send Email</a>
                </div>
                <div class="featured-item bounce-hover">
                    <h3>📞 Phone Support</h3>
                    <p>1-800-AMZ-HELP</p>
                    <a href="tel:1-800-269-4357" class="cta-button">Call Now</a>
                </div>
                <div class="featured-item bounce-hover">
                    <h3>💬 Live Chat</h3>
                    <p>Available 24/7</p>
                    <a href="#" class="cta-button">Start Chat</a>
                </div>
            </div>
        </section>
    </main>
</body>
</html>'''

# Save all the additional pages
with open('products.html', 'w', encoding='utf-8') as f:
    f.write(products_page)

with open('offers.html', 'w', encoding='utf-8') as f:
    f.write(offers_page)

with open('contact.html', 'w', encoding='utf-8') as f:
    f.write(contact_page)

print("Additional HTML pages created successfully!")
print("Files created:")
print("- products.html")
print("- offers.html") 
print("- contact.html")