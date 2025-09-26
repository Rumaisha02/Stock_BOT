from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
import time
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# Product URLs
URLS = {
    "Amazon": "https://www.amazon.in/dp/B0DL37RMVB",
    "Flipkart": "https://www.flipkart.com/p/itm3ee88ea77b7fe"
}

# Email setup
EMAIL = "yamira241997@gmail.com"
PASSWORD = "poqg xbun ohfi uuru"  # Google App Password
TO_EMAIL = "yamira241997@gmail.com"

# Selenium browser setup
options = webdriver.ChromeOptions()
options.add_argument("--headless")  # Run without opening a browser
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

def check_amazon(url):
    driver.get(url)
    time.sleep(3)  # Wait for page to load

    try:
        price = driver.find_element(By.CLASS_NAME, "a-price-whole").text.replace(",", "")
        stock = driver.find_element(By.ID, "availability").text.lower()
        return "in stock" in stock, int(price)
    except:
        return False, None

def check_flipkart(url):
    driver.get(url)
    time.sleep(3)

    try:
        price = driver.find_element(By.CLASS_NAME, "_30jeq3").text.replace("₹","").replace(",","")
        stock = driver.find_element(By.CLASS_NAME, "_2KpZ6l").text.lower()
        return "add to cart" in stock, int(price)
    except:
        return False, None

def send_email(site, url, price):
    # Create MIME email to support emojis
    msg = MIMEMultipart()
    msg['From'] = EMAIL
    msg['To'] = TO_EMAIL
    msg['Subject'] = f"🚨 {site} Product Alert!"

    body = f"Product is back in stock for ₹{price}!\nCheck here: {url}"
    msg.attach(MIMEText(body, 'plain', 'utf-8'))

    # Send email
    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.starttls()
    server.login(EMAIL, PASSWORD)
    server.send_message(msg)
    server.quit()

    print(f"📧 Email sent for {site}!")

def check_all():
    for site, url in URLS.items():
        if "amazon" in url:
            in_stock, price = check_amazon(url)
        else:
            in_stock, price = check_flipkart(url)

        if in_stock and price is not None and price < 1500:
            send_email(site, url, price)

# Run every 15 minutes
while True:
    check_all()
    time.sleep(900)  # 15 mins
