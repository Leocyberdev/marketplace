import os
import logging
from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify
from models import Product, Category, ScrapingSource, init_data
from scraper import scrape_product_data
from ai_search import search_products_with_ai, filter_products_by_criteria
from werkzeug.middleware.proxy_fix import ProxyFix

# Configure logging
logging.basicConfig(level=logging.DEBUG)

# Create Flask app
app = Flask(__name__)
app.secret_key = os.environ.get("SESSION_SECRET", "fallback_secret_key_for_development")
app.wsgi_app = ProxyFix(app.wsgi_app, x_proto=1, x_host=1)

# Initialize data
products, categories, scraping_sources = init_data()

@app.route('/')
def index():
    """Main route - redirects to store or admin based on login status"""
    if session.get('is_admin'):
        return redirect(url_for('admin_dashboard'))
    return redirect(url_for('store_index'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    """Handle login for admin and customers"""
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        if username == 'admin' and password == 'admin123':
            session['is_admin'] = True
            session['username'] = username
            flash('Login realizado com sucesso!', 'success')
            return redirect(url_for('admin_dashboard'))
        else:
            # Customer login (any other credentials redirect to store)
            session['is_admin'] = False
            session['username'] = username
            flash('Bem-vindo à nossa loja!', 'success')
            return redirect(url_for('store_index'))
    
    return render_template('admin/login.html')

@app.route('/logout')
def logout():
    """Logout user"""
    session.clear()
    flash('Logout realizado com sucesso!', 'info')
    return redirect(url_for('login'))

# Admin routes
@app.route('/admin')
def admin_dashboard():
    """Admin dashboard"""
    if not session.get('is_admin'):
        return redirect(url_for('login'))
    
    total_products = len(products)
    total_categories = len(categories)
    total_sources = len(scraping_sources)
    
    return render_template('admin/dashboard.html', 
                         total_products=total_products,
                         total_categories=total_categories,
                         total_sources=total_sources)

@app.route('/admin/products')
def admin_products():
    """Manage products"""
    if not session.get('is_admin'):
        return redirect(url_for('login'))
    
    return render_template('admin/products.html', products=products, categories=categories)

@app.route('/admin/products/add', methods=['POST'])
def admin_add_product():
    """Add new product"""
    if not session.get('is_admin'):
        return redirect(url_for('login'))
    
    try:
        name = request.form.get('name')
        description = request.form.get('description', '')
        price_str = request.form.get('price')
        category_id_str = request.form.get('category_id')
        affiliate_url = request.form.get('affiliate_url', '')
        image_url = request.form.get('image_url', '')
        
        if not name or not price_str or not category_id_str:
            raise ValueError("Campos obrigatórios não preenchidos")
        
        product_data = {
            'name': name,
            'description': description,
            'price': float(price_str),
            'category_id': int(category_id_str),
            'affiliate_url': affiliate_url,
            'image_url': image_url,
        }
        
        product = Product(**product_data)
        products.append(product)
        flash('Produto adicionado com sucesso!', 'success')
        
    except Exception as e:
        flash(f'Erro ao adicionar produto: {str(e)}', 'error')
    
    return redirect(url_for('admin_products'))

@app.route('/admin/products/delete/<int:product_id>')
def admin_delete_product(product_id):
    """Delete product"""
    if not session.get('is_admin'):
        return redirect(url_for('login'))
    
    global products
    products = [p for p in products if p.id != product_id]
    flash('Produto removido com sucesso!', 'success')
    
    return redirect(url_for('admin_products'))

@app.route('/admin/categories')
def admin_categories():
    """Manage categories"""
    if not session.get('is_admin'):
        return redirect(url_for('login'))
    
    return render_template('admin/categories.html', categories=categories)

@app.route('/admin/categories/add', methods=['POST'])
def admin_add_category():
    """Add new category"""
    if not session.get('is_admin'):
        return redirect(url_for('login'))
    
    try:
        name = request.form.get('name')
        description = request.form.get('description', '')
        
        if not name:
            raise ValueError("Nome da categoria é obrigatório")
        
        category = Category(name=name, description=description)
        categories.append(category)
        flash('Categoria adicionada com sucesso!', 'success')
        
    except Exception as e:
        flash(f'Erro ao adicionar categoria: {str(e)}', 'error')
    
    return redirect(url_for('admin_categories'))

@app.route('/admin/categories/delete/<int:category_id>')
def admin_delete_category(category_id):
    """Delete category"""
    if not session.get('is_admin'):
        return redirect(url_for('login'))
    
    global categories
    categories = [c for c in categories if c.id != category_id]
    flash('Categoria removida com sucesso!', 'success')
    
    return redirect(url_for('admin_categories'))

@app.route('/admin/scraping')
def admin_scraping():
    """Manage scraping sources"""
    if not session.get('is_admin'):
        return redirect(url_for('login'))
    
    return render_template('admin/scraping.html', sources=scraping_sources, categories=categories)

@app.route('/admin/scraping/add', methods=['POST'])
def admin_add_scraping_source():
    """Add new scraping source"""
    if not session.get('is_admin'):
        return redirect(url_for('login'))
    
    try:
        affiliate_url = request.form.get('affiliate_url')
        company_name = request.form.get('company_name')
        category_id_str = request.form.get('category_id')
        
        if not affiliate_url or not company_name or not category_id_str:
            raise ValueError("Todos os campos são obrigatórios")
        
        source_data = {
            'affiliate_url': affiliate_url,
            'company_name': company_name,
            'category_id': int(category_id_str)
        }
        
        source = ScrapingSource(**source_data)
        scraping_sources.append(source)
        flash('Fonte de scraping adicionada com sucesso!', 'success')
        
    except Exception as e:
        flash(f'Erro ao adicionar fonte: {str(e)}', 'error')
    
    return redirect(url_for('admin_scraping'))

@app.route('/admin/scraping/execute/<int:source_id>')
def admin_execute_scraping(source_id):
    """Execute scraping for a specific source"""
    if not session.get('is_admin'):
        return redirect(url_for('login'))
    
    source = next((s for s in scraping_sources if s.id == source_id), None)
    if not source:
        flash('Fonte não encontrada!', 'error')
        return redirect(url_for('admin_scraping'))
    
    try:
        scraped_products = scrape_product_data(source.affiliate_url, source.category_id)
        products.extend(scraped_products)
        flash(f'Scraping executado com sucesso! {len(scraped_products)} produtos adicionados.', 'success')
        
    except Exception as e:
        flash(f'Erro durante o scraping: {str(e)}', 'error')
    
    return redirect(url_for('admin_scraping'))

# Store routes
@app.route('/store')
def store_index():
    """Store homepage"""
    # Get filter parameters
    category_id = request.args.get('category_id', type=int)
    min_price = request.args.get('min_price', type=float)
    max_price = request.args.get('max_price', type=float)
    
    # Filter products
    filtered_products = products
    
    if category_id:
        filtered_products = [p for p in filtered_products if p.category_id == category_id]
    
    if min_price is not None:
        filtered_products = [p for p in filtered_products if p.price >= min_price]
    
    if max_price is not None:
        filtered_products = [p for p in filtered_products if p.price <= max_price]
    
    return render_template('store/index.html', 
                         products=filtered_products, 
                         categories=categories,
                         selected_category=category_id)

@app.route('/store/search')
def store_search():
    """Search products with AI"""
    query = request.args.get('q', '').strip()
    category_id = request.args.get('category_id', type=int)
    min_price = request.args.get('min_price', type=float)
    max_price = request.args.get('max_price', type=float)
    
    if not query:
        flash('Por favor, digite um termo de busca.', 'warning')
        return redirect(url_for('store_index'))
    
    try:
        # Use AI for intelligent search
        ai_results = search_products_with_ai(query, products)
        
        # Apply additional filters
        filtered_results = filter_products_by_criteria(
            ai_results, 
            category_id=category_id,
            min_price=min_price,
            max_price=max_price
        )
        
        return render_template('store/search.html', 
                             products=filtered_results,
                             categories=categories,
                             query=query,
                             selected_category=category_id)
        
    except Exception as e:
        logging.error(f"Search error: {str(e)}")
        flash('Erro na busca. Tente novamente.', 'error')
        return redirect(url_for('store_index'))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
