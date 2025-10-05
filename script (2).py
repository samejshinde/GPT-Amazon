# Now let's create the enhanced CSS file with smooth scrolling, borders, hover effects, and bouncing animations
enhanced_css_content = '''/* Enhanced Amazon Website Styles with Dynamic Features */

* {
    margin: 0px;
    font-family: Arial, Helvetica, sans-serif;
    box-sizing: border-box;
}

/* Smooth Scrolling */
html {
    scroll-behavior: smooth;
}

body {
    background-color: #f0f2f2;
    line-height: 1.6;
}

/* Enhanced Navbar */
.navbar {
    position: fixed;
    top: 0px;
    width: 100%;
    height: 60px;
    background: linear-gradient(135deg, #0f1111 0%, #1a1a1a 100%);
    color: white;
    display: flex;
    align-items: center;
    justify-content: space-evenly;
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
    z-index: 1000;
    transition: all 0.3s ease;
}

.nav-logo {
    height: 50px;
    width: 100px;
}

.logo {
    background-image: url("amazon_logo.png");
    background-size: cover;
    height: 50px;
    width: 100%;
    transition: transform 0.3s ease;
}

.logo:hover {
    transform: scale(1.05);
}

/* Enhanced Border Effects */
.border {
    border: 2px solid transparent;
    border-radius: 8px;
    padding: 8px;
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
    position: relative;
    overflow: hidden;
}

.border::before {
    content: '';
    position: absolute;
    top: 0;
    left: -100%;
    width: 100%;
    height: 100%;
    background: linear-gradient(90deg, transparent, rgba(255,255,255,0.2), transparent);
    transition: left 0.5s;
}

.border:hover {
    border: 2px solid #ff9900;
    background: rgba(255, 153, 0, 0.1);
    transform: translateY(-2px);
    box-shadow: 0 6px 20px rgba(255, 153, 0, 0.3);
}

.border:hover::before {
    left: 100%;
}

/* Enhanced Navigation Menu */
.main-nav {
    background: linear-gradient(135deg, #232f3e 0%, #37475a 100%);
    padding: 15px 0;
    display: flex;
    justify-content: center;
    flex-wrap: wrap;
    gap: 10px;
    margin-top: 60px;
    box-shadow: 0 2px 10px rgba(0, 0, 0, 0.2);
}

.nav-link {
    color: #ffffff;
    text-decoration: none;
    padding: 10px 20px;
    border-radius: 25px;
    font-weight: 500;
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
    position: relative;
    overflow: hidden;
    background: transparent;
    border: 2px solid transparent;
}

.nav-link::before {
    content: '';
    position: absolute;
    top: 0;
    left: -100%;
    width: 100%;
    height: 100%;
    background: linear-gradient(90deg, #ff9900, #ffb84d);
    transition: left 0.4s ease;
    z-index: -1;
}

.nav-link:hover,
.nav-link.active {
    color: #0f1111;
    border-color: #ff9900;
    transform: translateY(-3px) scale(1.05);
    box-shadow: 0 8px 25px rgba(255, 153, 0, 0.4);
}

.nav-link:hover::before,
.nav-link.active::before {
    left: 0;
}

.nav-link.external {
    background: linear-gradient(135deg, #e74c3c, #c0392b);
    border-color: #e74c3c;
}

.nav-link.external:hover {
    background: linear-gradient(135deg, #c0392b, #a93226);
    transform: translateY(-3px) scale(1.08);
}

/* Box 2 - Address */
.add-first {
    color: #cccccc;
    font-size: 0.85rem;
    margin-left: 15px;
}

.add-second {
    font-size: 1rem;
    margin: 3px;
}

.add-icon {
    display: flex;
    align-items: center;
}

/* Enhanced Search Box */
.nav-search {
    display: flex;
    width: 620px;
    height: 40px;
    background: linear-gradient(135deg, #ffffff, #f8f9fa);
    border-radius: 20px;
    justify-content: space-evenly;
    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
    border: 2px solid transparent;
    transition: all 0.3s ease;
}

.nav-search:focus-within {
    border-color: #ff9900;
    box-shadow: 0 6px 20px rgba(255, 153, 0, 0.3);
    transform: scale(1.02);
}

.search-select {
    background-color: #f3f3f3;
    width: 50px;
    text-align: center;
    border-top-left-radius: 20px;
    border-bottom-left-radius: 20px;
    border: none;
    transition: background-color 0.3s ease;
}

.search-select:hover {
    background-color: #e9ecef;
}

.search-input {
    width: 100%;
    font-size: 1rem;
    border: none;
    padding: 0 15px;
    background: transparent;
    outline: none;
}

.search-icon {
    width: 45px;
    display: flex;
    justify-content: center;
    align-items: center;
    font-size: 1.2rem;
    background: linear-gradient(135deg, #ff9900, #ffb84d);
    color: #0f1111;
    border-top-right-radius: 20px;
    border-bottom-right-radius: 20px;
    cursor: pointer;
    transition: all 0.3s ease;
}

.search-icon:hover {
    background: linear-gradient(135deg, #ffb84d, #ff9900);
    transform: scale(1.1);
}

/* Sign-in and Cart */
.nav-signin {
    font-size: 0.85rem;
    font-weight: 700;
}

.nav-return {
    font-size: 0.85rem;
    font-weight: 700;
}

.nav-cart {
    font-size: 0.85rem;
    font-weight: 700;
    display: flex;
    align-items: center;
    gap: 5px;
}

.nav-second {
    font-size: 0.7rem;
    font-weight: 700;
}

/* Panel */
.panel {
    height: 40px;
    background: linear-gradient(135deg, #37475a, #232f3e);
    display: flex;
    color: white;
    align-items: center;
    justify-content: space-evenly;
    box-shadow: 0 2px 8px rgba(0, 0, 0, 0.2);
}

.panel-ops p {
    display: inline;
    margin-left: 15px;
    cursor: pointer;
    transition: all 0.3s ease;
    padding: 5px 10px;
    border-radius: 15px;
}

.panel-ops p:hover {
    background: rgba(255, 153, 0, 0.2);
    transform: translateY(-2px);
}

.panel-deals {
    font-size: 0.9rem;
    font-weight: 700;
    color: #ff9900;
    animation: glow 2s ease-in-out infinite alternate;
}

@keyframes glow {
    from { text-shadow: 0 0 5px #ff9900; }
    to { text-shadow: 0 0 20px #ff9900, 0 0 30px #ff9900; }
}

/* Hero Section */
.hero-section {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    min-height: 400px;
    display: flex;
    align-items: center;
    justify-content: center;
    text-align: center;
    color: white;
}

.hero-msg {
    background: rgba(255, 255, 255, 0.1);
    color: #ffffff;
    height: auto;
    padding: 30px;
    border-radius: 20px;
    backdrop-filter: blur(10px);
    border: 1px solid rgba(255, 255, 255, 0.2);
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.3);
    transition: all 0.3s ease;
    max-width: 800px;
}

.hero-msg:hover {
    transform: translateY(-10px);
    box-shadow: 0 20px 40px rgba(0, 0, 0, 0.4);
}

.hero-link {
    color: #ff9900;
    text-decoration: none;
    font-weight: bold;
    transition: all 0.3s ease;
    padding: 5px 10px;
    border-radius: 15px;
}

.hero-link:hover {
    background: rgba(255, 153, 0, 0.2);
    transform: scale(1.05);
}

/* Section Titles */
.section-title {
    text-align: center;
    font-size: 2.5rem;
    color: #232f3e;
    margin: 40px 0;
    position: relative;
    animation: slideInDown 1s ease-out;
}

.section-title::after {
    content: '';
    position: absolute;
    bottom: -10px;
    left: 50%;
    transform: translateX(-50%);
    width: 100px;
    height: 4px;
    background: linear-gradient(90deg, #ff9900, #ffb84d);
    border-radius: 2px;
}

@keyframes slideInDown {
    from {
        opacity: 0;
        transform: translateY(-50px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

/* Enhanced Shop Section */
.shop-section {
    padding: 60px 20px;
    background: linear-gradient(135deg, #f8f9fa 0%, #e9ecef 100%);
    margin: 20px 0;
}

.shop-container {
    display: flex;
    flex-wrap: wrap;
    justify-content: center;
    gap: 20px;
    max-width: 1200px;
    margin: 0 auto;
}

/* Enhanced Box Styles with Bouncing Animation */
.box {
    height: 400px;
    width: 300px;
    background: linear-gradient(135deg, #ffffff 0%, #f8f9fa 100%);
    border-radius: 20px;
    margin-top: 15px;
    border: 3px solid transparent;
    background-clip: padding-box;
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.1);
    transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
    position: relative;
    overflow: hidden;
}

.box::before {
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    bottom: 0;
    background: linear-gradient(135deg, #ff9900, #ffb84d, #ff6b6b, #4ecdc4);
    margin: -3px;
    border-radius: 20px;
    z-index: -1;
    opacity: 0;
    transition: opacity 0.4s ease;
}

.box:hover::before {
    opacity: 1;
}

.box:hover {
    transform: translateY(-15px) scale(1.05);
    box-shadow: 0 25px 50px rgba(0, 0, 0, 0.2);
}

/* Bouncing Animation */
.bounce-hover:hover {
    animation: bounce 0.8s ease-in-out;
}

@keyframes bounce {
    0%, 20%, 50%, 80%, 100% {
        transform: translateY(-15px) scale(1.05);
    }
    40% {
        transform: translateY(-25px) scale(1.08);
    }
    60% {
        transform: translateY(-10px) scale(1.03);
    }
}

.box-content {
    padding: 20px;
    height: 100%;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
}

.box-content h2 {
    font-size: 1.5rem;
    font-weight: bold;
    color: #232f3e;
    margin-bottom: 20px;
    text-align: center;
    transition: all 0.3s ease;
}

.box:hover .box-content h2 {
    color: #ff9900;
    transform: scale(1.1);
}

.box-img {
    height: 250px;
    background-size: cover;
    background-position: center;
    border-radius: 15px;
    margin: 20px 0;
    transition: all 0.4s ease;
    border: 3px solid transparent;
}

.box:hover .box-img {
    transform: scale(1.1) rotate(2deg);
    border-color: #ff9900;
    box-shadow: 0 10px 25px rgba(255, 153, 0, 0.3);
}

/* Enhanced Shop Links */
.shop-link {
    color: #ff9900;
    font-size: 1rem;
    font-weight: bold;
    text-decoration: none;
    background: linear-gradient(135deg, #fff 0%, #f8f9fa 100%);
    padding: 12px 24px;
    border-radius: 25px;
    border: 2px solid #ff9900;
    text-align: center;
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
    display: block;
    position: relative;
    overflow: hidden;
}

.shop-link::before {
    content: '';
    position: absolute;
    top: 0;
    left: -100%;
    width: 100%;
    height: 100%;
    background: linear-gradient(90deg, #ff9900, #ffb84d);
    transition: left 0.4s ease;
    z-index: -1;
}

.shop-link:hover {
    color: white;
    transform: translateY(-3px) scale(1.05);
    box-shadow: 0 10px 25px rgba(255, 153, 0, 0.4);
}

.shop-link:hover::before {
    left: 0;
}

/* Featured Section */
.featured-section {
    padding: 60px 20px;
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    color: white;
    text-align: center;
}

.featured-section .section-title {
    color: white;
}

.featured-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
    gap: 30px;
    max-width: 1200px;
    margin: 0 auto;
}

.featured-item {
    background: rgba(255, 255, 255, 0.1);
    padding: 30px;
    border-radius: 20px;
    backdrop-filter: blur(10px);
    border: 1px solid rgba(255, 255, 255, 0.2);
    transition: all 0.4s ease;
}

.featured-item:hover {
    transform: translateY(-10px) scale(1.05);
    background: rgba(255, 255, 255, 0.2);
    box-shadow: 0 20px 40px rgba(0, 0, 0, 0.3);
}

.featured-item h3 {
    font-size: 1.8rem;
    margin-bottom: 15px;
    color: #ff9900;
}

.featured-item p {
    font-size: 1.1rem;
    margin-bottom: 20px;
    opacity: 0.9;
}

/* CTA Button */
.cta-button {
    display: inline-block;
    background: linear-gradient(135deg, #ff9900, #ffb84d);
    color: white;
    padding: 15px 30px;
    border-radius: 30px;
    text-decoration: none;
    font-weight: bold;
    font-size: 1.1rem;
    transition: all 0.3s ease;
    border: 2px solid transparent;
}

.cta-button:hover {
    background: linear-gradient(135deg, #ffb84d, #ff9900);
    transform: translateY(-3px) scale(1.1);
    box-shadow: 0 15px 30px rgba(255, 153, 0, 0.4);
    border-color: white;
}

/* Enhanced Footer */
.foot-panel {
    background: linear-gradient(135deg, #232f3e 0%, #0f1111 100%);
    color: white;
    margin-top: 50px;
}

.foot-panel1 {
    background-color: #37475a;
    color: white;
    height: 50px;
    display: flex;
    justify-content: center;
    align-items: center;
    font-size: 0.85rem;
    font-weight: 700;
}

.back-to-top {
    color: white;
    text-decoration: none;
    padding: 15px 30px;
    transition: all 0.3s ease;
    border-radius: 25px;
}

.back-to-top:hover {
    background: rgba(255, 153, 0, 0.2);
    transform: translateY(-3px);
}

.foot-panel2 {
    background-color: #232f3e;
    color: white;
    height: auto;
    display: flex;
    justify-content: space-evenly;
    padding: 40px 20px;
    flex-wrap: wrap;
}

.foot-panel2 ul {
    list-style: none;
    margin: 20px 0;
}

.foot-panel2 ul p {
    font-size: 1rem;
    font-weight: 700;
    margin-bottom: 15px;
    color: #ff9900;
}

.foot-panel2 ul a {
    display: block;
    font-size: 0.85rem;
    margin-top: 10px;
    color: #dddddd;
    text-decoration: none;
    transition: all 0.3s ease;
    padding: 5px 10px;
    border-radius: 10px;
}

.foot-panel2 ul a:hover {
    color: #ff9900;
    background: rgba(255, 153, 0, 0.1);
    transform: translateX(10px);
}

.foot-panel3 {
    background-color: #232f3e;
    color: white;
    border-top: 0.5px solid #5a6c7d;
    height: 70px;
    display: flex;
    justify-content: center;
    align-items: center;
}

.foot-panel4 {
    background-color: #0f1111;
    color: white;
    height: 80px;
    font-size: 0.7rem;
    text-align: center;
    padding: 20px;
}

.foot-panel4 .pages {
    margin-bottom: 15px;
}

.foot-panel4 .pages a {
    color: #dddddd;
    text-decoration: none;
    margin: 0 15px;
    transition: color 0.3s ease;
}

.foot-panel4 .pages a:hover {
    color: #ff9900;
}

.copyright {
    color: #999999;
    font-size: 0.6rem;
}

/* Responsive Design */
@media (max-width: 768px) {
    .shop-container {
        flex-direction: column;
        align-items: center;
    }
    
    .box {
        width: 90%;
        max-width: 350px;
    }
    
    .nav-search {
        width: 90%;
        max-width: 400px;
    }
    
    .main-nav {
        padding: 10px;
        gap: 5px;
    }
    
    .nav-link {
        padding: 8px 15px;
        font-size: 0.9rem;
    }
    
    .section-title {
        font-size: 2rem;
    }
    
    .featured-grid {
        grid-template-columns: 1fr;
    }
}

/* Scroll-triggered animations */
@keyframes fadeInUp {
    from {
        opacity: 0;
        transform: translateY(30px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

.box {
    animation: fadeInUp 0.6s ease-out;
}

.box:nth-child(2) { animation-delay: 0.2s; }
.box:nth-child(3) { animation-delay: 0.4s; }
.box:nth-child(4) { animation-delay: 0.6s; }

/* Loading animation for images */
.box-img {
    background-color: #f0f2f2;
    position: relative;
}

.box-img::before {
    content: '';
    position: absolute;
    top: 50%;
    left: 50%;
    transform: translate(-50%, -50%);
    width: 40px;
    height: 40px;
    border: 4px solid #f3f3f3;
    border-top: 4px solid #ff9900;
    border-radius: 50%;
    animation: spin 1s linear infinite;
}

@keyframes spin {
    0% { transform: translate(-50%, -50%) rotate(0deg); }
    100% { transform: translate(-50%, -50%) rotate(360deg); }
}

/* Hide loading spinner when image loads */
.box-img[style*="background-image"]::before {
    display: none;
}
'''

# Save the enhanced CSS file
with open('enhanced-style.css', 'w', encoding='utf-8') as f:
    f.write(enhanced_css_content)

print("Enhanced CSS file created successfully!")
print("File saved as: enhanced-style.css")