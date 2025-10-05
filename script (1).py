# Let's create the enhanced HTML file with smooth scrolling, more anchor tags, and dynamic features
enhanced_html_content = '''<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Amazon - Enhanced</title>
    <link rel="stylesheet" href="enhanced-style.css">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/7.0.1/css/all.min.css"
        integrity="sha512-2SwdPD6INVrV/lHTZbO2nodKhrnDdJK9/kg2XD1r9uGqPo1cUbujc+IYdlYdEErWNu69gVcYgdxlmVmzTWnetw=="
        crossorigin="anonymous" referrerpolicy="no-referrer" />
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
                <select class="search-select">
                    <option>All</option>
                </select>
                <input placeholder="Search Amazon" class="search-input">
                <div class="search-icon">
                    <i class="fa-solid fa-magnifying-glass"></i>
                </div>
            </div>

            <div class="nav-signin border">
                <p><span>Hello, sign in</span></p>
                <p class="nav-second">Account & Lists</p>
            </div>

            <div class="nav-return border">
                <p><span>Returns</span></p>
                <p class="nav-second">& Orders</p>
            </div>

            <div class="nav-cart border">
                <i class="fa-solid fa-cart-shopping"></i>
                Cart
            </div>
        </div>

        <!-- Enhanced Navigation Menu -->
        <nav class="main-nav">
            <a href="#home" class="nav-link active">Home</a>
            <a href="#deals" class="nav-link">Today's Deals</a>
            <a href="#categories" class="nav-link">Categories</a>
            <a href="#electronics" class="nav-link">Electronics</a>
            <a href="#fashion" class="nav-link">Fashion</a>
            <a href="#footer" class="nav-link">About</a>
            <a href="products.html" class="nav-link external">Products Page</a>
            <a href="offers.html" class="nav-link external">Special Offers</a>
            <a href="contact.html" class="nav-link external">Contact Us</a>
        </nav>

        <div class="panel">
            <div class="panel-all">
                <i class="fa-solid fa-bars"></i>
                All
            </div>

            <div class="panel-ops">
                <p>Today's Deals</p>
                <p>Customer Service</p>
                <p>Registry</p>
                <p>Gift Cards</p>
                <p>Sell</p>
            </div>

            <div class="panel-deals">
                Shop deals in Electronics
            </div>
        </div>
    </header>

    <!-- Main Content with Sections for Smooth Scrolling -->
    <main>
        <section id="home" class="hero-section">
            <div class="hero-msg">
                <p>You are on amazon.com. You can also shop on Amazon India for millions of products with fast local delivery. 
                <a href="https://amazon.in" class="hero-link">Click here to go to amazon.in</a></p>
            </div>
        </section>

        <section id="deals" class="shop-section">
            <h2 class="section-title">Today's Best Deals</h2>
            <div class="shop-container">
                <div class="box1 box bounce-hover">
                    <div class="box-content">
                        <h2>Clothes</h2>
                        <div class="box-img" style="background-image: url('box1_image.jpg');"></div>
                        <a href="clothes.html" class="shop-link">See more</a>
                    </div>
                </div>

                <div class="box2 box bounce-hover">
                    <div class="box-content">
                        <h2>Health & Personal Care</h2>
                        <div class="box-img" style="background-image: url('box2_image.jpg');"></div>
                        <a href="health.html" class="shop-link">See more</a>
                    </div>
                </div>

                <div class="box3 box bounce-hover">
                    <div class="box-content">
                        <h2>Furniture</h2>
                        <div class="box-img" style="background-image: url('box3_image.jpg');"></div>
                        <a href="furniture.html" class="shop-link">See more</a>
                    </div>
                </div>

                <div class="box4 box bounce-hover">
                    <div class="box-content">
                        <h2>Electronics</h2>
                        <div class="box-img" style="background-image: url('box4_image.jpg');"></div>
                        <a href="electronics.html" class="shop-link">See more</a>
                    </div>
                </div>
            </div>
        </section>

        <section id="categories" class="shop-section">
            <h2 class="section-title">Shop by Category</h2>
            <div class="shop-container">
                <div class="box5 box bounce-hover">
                    <div class="box-content">
                        <h2>Beauty picks</h2>
                        <div class="box-img" style="background-image: url('box5_image.jpg');"></div>
                        <a href="beauty.html" class="shop-link">See more</a>
                    </div>
                </div>

                <div class="box6 box bounce-hover">
                    <div class="box-content">
                        <h2>Pet Care</h2>
                        <div class="box-img" style="background-image: url('box6_image.jpg');"></div>
                        <a href="pets.html" class="shop-link">See more</a>
                    </div>
                </div>

                <div class="box7 box bounce-hover">
                    <div class="box-content">
                        <h2>New arrivals in Toys</h2>
                        <div class="box-img" style="background-image: url('box7_image.jpg');"></div>
                        <a href="toys.html" class="shop-link">See more</a>
                    </div>
                </div>

                <div class="box8 box bounce-hover">
                    <div class="box-content">
                        <h2>Discover fashion trends</h2>
                        <div class="box-img" style="background-image: url('box8_image.jpg');"></div>
                        <a href="fashion.html" class="shop-link">See more</a>
                    </div>
                </div>
            </div>
        </section>

        <section id="electronics" class="featured-section">
            <h2 class="section-title">Featured Electronics</h2>
            <div class="featured-grid">
                <div class="featured-item bounce-hover">
                    <h3>Smartphones</h3>
                    <p>Latest models with amazing features</p>
                    <a href="smartphones.html" class="cta-button">Explore Now</a>
                </div>
                <div class="featured-item bounce-hover">
                    <h3>Laptops</h3>
                    <p>High-performance computers for work and play</p>
                    <a href="laptops.html" class="cta-button">Shop Now</a>
                </div>
                <div class="featured-item bounce-hover">
                    <h3>Smart TV</h3>
                    <p>Ultra HD entertainment for your home</p>
                    <a href="tvs.html" class="cta-button">View Deals</a>
                </div>
            </div>
        </section>

        <section id="fashion" class="featured-section">
            <h2 class="section-title">Fashion Forward</h2>
            <div class="featured-grid">
                <div class="featured-item bounce-hover">
                    <h3>Men's Fashion</h3>
                    <p>Trendy clothes for the modern man</p>
                    <a href="mens-fashion.html" class="cta-button">Shop Men</a>
                </div>
                <div class="featured-item bounce-hover">
                    <h3>Women's Fashion</h3>
                    <p>Elegant styles for every occasion</p>
                    <a href="womens-fashion.html" class="cta-button">Shop Women</a>
                </div>
                <div class="featured-item bounce-hover">
                    <h3>Accessories</h3>
                    <p>Complete your look with perfect accessories</p>
                    <a href="accessories.html" class="cta-button">Browse All</a>
                </div>
            </div>
        </section>
    </main>

    <footer id="footer" class="foot-panel">
        <div class="foot-panel1">
            <a href="#home" class="back-to-top">Back to top</a>
        </div>

        <div class="foot-panel2">
            <ul>
                <p>Get to Know Us</p>
                <a href="about.html">About Us</a>
                <a href="careers.html">Careers</a>
                <a href="press.html">Press Releases</a>
                <a href="amazon-cares.html">Amazon Cares</a>
            </ul>

            <ul>
                <p>Connect with Us</p>
                <a href="facebook.html">Facebook</a>
                <a href="twitter.html">Twitter</a>
                <a href="instagram.html">Instagram</a>
            </ul>

            <ul>
                <p>Make Money with Us</p>
                <a href="sell.html">Sell on Amazon</a>
                <a href="affiliate.html">Affiliate Program</a>
                <a href="advertise.html">Advertise Your Products</a>
            </ul>

            <ul>
                <p>Let Us Help You</p>
                <a href="help.html">Help Center</a>
                <a href="shipping.html">Shipping Info</a>
                <a href="returns.html">Returns & Replacements</a>
            </ul>
        </div>

        <div class="foot-panel3">
            <div class="logo"></div>
        </div>

        <div class="foot-panel4">
            <div class="pages">
                <a href="conditions.html">Conditions of Use</a>
                <a href="privacy.html">Privacy Notice</a>
                <a href="ads.html">Interest-Based Ads</a>
            </div>
            <div class="copyright">
                © 1996-2023, Amazon.com, Inc. or its affiliates
            </div>
        </div>
    </footer>

    <!-- Smooth Scroll JavaScript Enhancement -->
    <script>
        // Enhanced smooth scrolling for anchor links
        document.querySelectorAll('a[href^="#"]').forEach(anchor => {
            anchor.addEventListener('click', function (e) {
                e.preventDefault();
                const target = document.querySelector(this.getAttribute('href'));
                if (target) {
                    target.scrollIntoView({
                        behavior: 'smooth',
                        block: 'start'
                    });
                }
            });
        });

        // Add active class to navigation links based on scroll position
        window.addEventListener('scroll', function() {
            let current = '';
            const sections = document.querySelectorAll('section');
            
            sections.forEach(section => {
                const sectionTop = section.offsetTop;
                const sectionHeight = section.clientHeight;
                if (scrollY >= (sectionTop - 200)) {
                    current = section.getAttribute('id');
                }
            });

            document.querySelectorAll('.nav-link').forEach(link => {
                link.classList.remove('active');
                if (link.getAttribute('href') === '#' + current) {
                    link.classList.add('active');
                }
            });
        });
    </script>

</body>
</html>'''

# Save the enhanced HTML file
with open('enhanced-index.html', 'w', encoding='utf-8') as f:
    f.write(enhanced_html_content)

print("Enhanced HTML file created successfully!")
print("File saved as: enhanced-index.html")