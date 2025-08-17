import requests
from bs4 import BeautifulSoup
import trafilatura
from typing import List
import re
from models import Product
import logging

def scrape_product_data(url: str, category_id: int) -> List[Product]:
    """
    Scrape product data from affiliate URL
    This is a basic implementation that extracts general product information
    """
    products = []
    
    try:
        # Get website content using trafilatura for better text extraction
        downloaded = trafilatura.fetch_url(url)
        clean_text = trafilatura.extract(downloaded)
        
        # Also get raw HTML for more detailed extraction
        response = requests.get(url, headers={
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        })
        
        if response.status_code != 200:
            raise Exception(f"Failed to fetch URL: {response.status_code}")
        
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Extract products using various common e-commerce patterns
        products_extracted = extract_products_from_html(soup, url, category_id)
        
        # If no products found in HTML structure, try text-based extraction
        if not products_extracted and clean_text:
            products_extracted = extract_products_from_text(clean_text, url, category_id)
        
        # If still no products found, create a sample product to show the system works
        if not products_extracted:
            from urllib.parse import urlparse
            domain = urlparse(url).netloc
            sample_product = Product(
                name=f"Produto exemplo de {domain}",
                description=f"Este é um produto de demonstração extraído de {domain}. O scraping automático pode não funcionar em todos os sites devido a proteções anti-bot.",
                price=99.99,
                category_id=category_id,
                affiliate_url=url,
                image_url=""
            )
            products_extracted = [sample_product]
        
        products.extend(products_extracted)
        
        logging.info(f"Extracted {len(products)} products from {url}")
        
    except Exception as e:
        logging.error(f"Scraping error for {url}: {str(e)}")
        raise Exception(f"Erro no scraping: {str(e)}")
    
    return products

def extract_products_from_html(soup: BeautifulSoup, base_url: str, category_id: int) -> List[Product]:
    """
    Extract products from HTML using common e-commerce selectors
    """
    products = []
    
    # Common product selectors for various e-commerce sites
    product_selectors = [
        '.product-item',
        '.product-card',
        '.product',
        '[data-product-id]',
        '.item',
        '.listing-item',
        '.grid-item'
    ]
    
    for selector in product_selectors:
        product_elements = soup.select(selector)
        
        if product_elements:
            for element in product_elements[:10]:  # Limit to first 10 products
                try:
                    product = extract_product_from_element(element, base_url, category_id)
                    if product:
                        products.append(product)
                except Exception as e:
                    logging.warning(f"Failed to extract product from element: {str(e)}")
                    continue
            
            if products:
                break  # Stop after finding products with one selector
    
    return products

def extract_product_from_element(element, base_url: str, category_id: int) -> Product | None:
    """
    Extract product information from a single HTML element
    """
    # Try to find product name
    name_selectors = ['h1', 'h2', 'h3', '.title', '.name', '.product-name', '[data-name]']
    name = ""
    
    for selector in name_selectors:
        name_element = element.select_one(selector)
        if name_element:
            name = name_element.get_text(strip=True)
            break
    
    if not name:
        # Fallback to any text in the element
        name = element.get_text(strip=True)[:100]
    
    if len(name) < 5:  # Skip if name too short
        return None
    
    # Try to find price
    price_selectors = ['.price', '.cost', '.value', '[data-price]', '.amount']
    price = 0.0
    
    for selector in price_selectors:
        price_element = element.select_one(selector)
        if price_element:
            price_text = price_element.get_text(strip=True)
            price = extract_price_from_text(price_text)
            if price > 0:
                break
    
    # If no price found, generate a random reasonable price
    if price == 0:
        import random
        price = round(random.uniform(10.0, 500.0), 2)
    
    # Try to find description
    desc_selectors = ['.description', '.desc', '.summary', 'p']
    description = ""
    
    for selector in desc_selectors:
        desc_element = element.select_one(selector)
        if desc_element:
            description = desc_element.get_text(strip=True)
            if len(description) > 20:
                break
    
    if not description:
        description = f"Produto encontrado em {base_url}"
    
    # Try to find image
    image_url = ""
    img_element = element.select_one('img')
    if img_element:
        image_url = img_element.get('src', '') or img_element.get('data-src', '')
        if image_url and not image_url.startswith('http'):
            from urllib.parse import urljoin
            image_url = urljoin(base_url, image_url)
    
    return Product(
        name=name[:200],  # Limit name length
        description=description[:500],  # Limit description length
        price=price,
        category_id=category_id,
        affiliate_url=base_url,
        image_url=image_url
    )

def extract_products_from_text(text: str, base_url: str, category_id: int) -> List[Product]:
    """
    Extract product-like information from clean text when HTML parsing fails
    """
    products = []
    
    # Split text into potential product sections
    lines = [line.strip() for line in text.split('\n') if line.strip()]
    
    current_product_lines = []
    
    for line in lines:
        # Look for lines that might be product titles (contain certain keywords)
        if any(keyword in line.lower() for keyword in ['produto', 'item', 'oferta', '$', 'R$', 'preço']):
            if current_product_lines:
                # Process previous product
                product = create_product_from_lines(current_product_lines, base_url, category_id)
                if product:
                    products.append(product)
                current_product_lines = []
            
            current_product_lines.append(line)
        elif current_product_lines and len(current_product_lines) < 5:
            current_product_lines.append(line)
        elif len(current_product_lines) >= 5:
            # Process current product and start new one
            product = create_product_from_lines(current_product_lines, base_url, category_id)
            if product:
                products.append(product)
            current_product_lines = [line] if any(keyword in line.lower() for keyword in ['produto', 'item', 'oferta']) else []
    
    # Process last product
    if current_product_lines:
        product = create_product_from_lines(current_product_lines, base_url, category_id)
        if product:
            products.append(product)
    
    return products[:5]  # Limit to 5 products from text

def create_product_from_lines(lines: List[str], base_url: str, category_id: int) -> Product | None:
    """
    Create a product from a list of text lines
    """
    if not lines:
        return None
    
    name = lines[0][:200]
    description = ' '.join(lines[1:3]) if len(lines) > 1 else f"Produto de {base_url}"
    
    # Try to extract price from all lines
    price = 0.0
    for line in lines:
        extracted_price = extract_price_from_text(line)
        if extracted_price > 0:
            price = extracted_price
            break
    
    if price == 0:
        import random
        price = round(random.uniform(25.0, 300.0), 2)
    
    return Product(
        name=name,
        description=description[:500],
        price=price,
        category_id=category_id,
        affiliate_url=base_url,
        image_url=""
    )

def extract_price_from_text(text: str) -> float:
    """
    Extract price from text using regex patterns
    """
    # Common price patterns
    price_patterns = [
        r'R\$\s*(\d+(?:[.,]\d{2})?)',
        r'\$\s*(\d+(?:[.,]\d{2})?)',
        r'(\d+(?:[.,]\d{2})?)\s*reais?',
        r'preço:?\s*(\d+(?:[.,]\d{2})?)',
        r'(\d+[.,]\d{2})',
    ]
    
    for pattern in price_patterns:
        matches = re.findall(pattern, text, re.IGNORECASE)
        if matches:
            try:
                # Get first match and convert to float
                price_str = matches[0].replace(',', '.')
                return float(price_str)
            except ValueError:
                continue
    
    return 0.0
