import requests, time
from bs4 import BeautifulSoup
from urllib.parse import urljoin

telegram_bot_token = '8063108827:AAFxCHXPCk7tdPYK9xuYPU4F3ufnmnp75PQ'
telegram_channel_id = '-1002784358881'  # Use correct channel ID

url = 'https://www.ethiobookreview.com/amharic'

def scrape_data(html_code):
    soup = BeautifulSoup(html_code, "lxml")
    books = []
    items = soup.find_all("div", class_="product")
    for item in items:
        img_tag = item.find("img")
        image_url = urljoin(url, img_tag["src"]) if img_tag else "Image URL not found"
        author = item.find("h5").text.strip() if item.find("h5") else "Author not found"
        category = item.find("h6").text.strip() if item.find("h6") else "Category not found"
        price_tag = item.find("h5", style="color:red; padding-top:5px;")
        price = price_tag.text.strip() if price_tag else "Price not found"
        books.append({"Image URL": image_url, "Author": author, "Category": category, "Price": price})
    return books

def send_book_to_telegram(book):
    send_photo_url = f"https://api.telegram.org/bot{telegram_bot_token}/sendPhoto"
    caption = f"<b>Author:</b> {book['Author']}\n<b>Category:</b> {book['Category']}\n<b>Price:</b> {book['Price']}"
    data = {
        "chat_id": telegram_channel_id,
        "photo": book['Image URL'],
        "caption": caption,
        "parse_mode": "HTML"
    }
    response = requests.post(send_photo_url, data=data)
    if response.status_code != 200:
        print(f"Failed to send: {response.text}")

# Main execution
try:
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    books = scrape_data(response.content)
    for book in books:
        send_book_to_telegram(book)
        time.sleep(5)  # Adjust as needed
except Exception as e:
    print(f"Error: {e}")
