# Read the existing HTML and CSS files to understand the structure
with open('index.html', 'r', encoding='utf-8') as f:
    html_content = f.read()

with open('style.css', 'r', encoding='utf-8') as f:
    css_content = f.read()

print("HTML Content Preview (first 1000 characters):")
print(html_content[:1000])
print("\n" + "="*50 + "\n")
print("CSS Content Preview (first 1000 characters):")
print(css_content[:1000])