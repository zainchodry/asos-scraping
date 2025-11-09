# 🛍️ ASOS Web Scraper (Selenium + BeautifulSoup)

This project scrapes product data (titles, prices, discounts) from the **ASOS Men’s Sale Jackets & Coats** section using **Selenium** and **BeautifulSoup**, and saves the results to both `.csv` and `.xlsx` files.

---

## 🚀 Features
✅ Scrapes product titles, prices, and discount details  
✅ Handles dynamic JavaScript-loaded content  
✅ Scrolls automatically to load more products  
✅ Exports data to `CSV` and `Excel`  
✅ Supports headless mode for background execution  
✅ Built with clean and reusable Python code  

---

## 📁 Project Structure

```
asos-scraping/
│
├── asos.py              # Main scraping script
├── README.md            # Project documentation
├── asos_data.csv        # Scraped data (CSV format)
├── asos_data.xlsx       # Scraped data (Excel format)
└── venv/                # Python virtual environment (optional)
```

---

## ⚙️ Requirements

- Python 3.8+
- Google Chrome (latest)
- ChromeDriver (compatible version)

---

## 📦 Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/zainchodry/asos-scraping.git
   cd asos-scraping
   ```

2. **Create & activate a virtual environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate   # Linux/macOS
   venv\Scripts\activate      # Windows
   ```

3. **Install dependencies**
   ```bash
   pip install selenium beautifulsoup4 pandas openpyxl
   ```

4. **Make sure ChromeDriver is installed and matches your Chrome version**
   - [Download ChromeDriver](https://chromedriver.chromium.org/downloads)
   - Add it to your system PATH.

---

## ▶️ Usage

Run the scraper:

```bash
python3 asos.py
```

The script will:
- Open ASOS Men’s Sale Jackets page  
- Wait for products to load  
- Scroll the page to fetch more items  
- Extract product data (title, price, discount)  
- Save it to:
  - `asos_data.csv`
  - `asos_data.xlsx`

---

## 📊 Example Output

| Title                                   | Price | Discount |
|----------------------------------------|--------|-----------|
| ASOS DESIGN puffer jacket in black     | £45.00 | 25% off  |
| Jack & Jones bomber jacket             | £60.00 | 30% off  |
| Pull&Bear overshirt in grey            | £35.99 | -        |

---

## 🧠 How It Works

1. **Selenium** launches Chrome in headless mode.  
2. The scraper waits for the product grid to render.  
3. The browser scrolls to load more items.  
4. The page source is parsed using **BeautifulSoup**.  
5. Extracted data is stored in a **Pandas DataFrame** and exported.

---

## 🐞 Troubleshooting

**1. Empty CSV file**
> Wait conditions or CSS selectors might have changed.  
Update selectors using `driver.page_source` in non-headless mode to inspect HTML.

**2. ChromeDriver version error**
> Ensure ChromeDriver version matches your Chrome browser.

**3. Access denied / bot detection**
> Try adding a real user-agent or reduce request speed with `time.sleep()`.

---

## 💡 Future Enhancements

- Add product image URLs  
- Scrape multiple ASOS categories  
- Integrate proxy rotation for anti-blocking  
- Add GUI to select category dynamically  
- Convert to Playwright for better JS rendering

---

## 🧑‍💻 Author

**Zain Choudry (Enigmatix)**  
📧 Email: razzaqzain546@gmail.com  
🌐 GitHub: [https://github.com/yourusername](https://github.com/zainchodry)

---

## 📜 License

This project is licensed under the **MIT License** — feel free to modify and distribute it.

---

**⭐ If you find this project helpful, please star the repo!**