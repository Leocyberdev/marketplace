from typing import List
from datetime import datetime

class Product:
    """Product model"""
    _id_counter = 1
    
    def __init__(self, name: str, description: str, price: float, category_id: int, 
                 affiliate_url: str = '', image_url: str = ''):
        self.id = Product._id_counter
        Product._id_counter += 1
        self.name = name
        self.description = description
        self.price = price
        self.category_id = category_id
        self.affiliate_url = affiliate_url
        self.image_url = image_url
        self.created_at = datetime.now()
    
    def get_category_name(self, categories: List['Category']) -> str:
        """Get category name for this product"""
        category = next((c for c in categories if c.id == self.category_id), None)
        return category.name if category else 'Sem Categoria'

class Category:
    """Category model"""
    _id_counter = 1
    
    def __init__(self, name: str, description: str = ''):
        self.id = Category._id_counter
        Category._id_counter += 1
        self.name = name
        self.description = description
        self.created_at = datetime.now()

class ScrapingSource:
    """Scraping source model"""
    _id_counter = 1
    
    def __init__(self, affiliate_url: str, company_name: str, category_id: int):
        self.id = ScrapingSource._id_counter
        ScrapingSource._id_counter += 1
        self.affiliate_url = affiliate_url
        self.company_name = company_name
        self.category_id = category_id
        self.created_at = datetime.now()
    
    def get_category_name(self, categories: List[Category]) -> str:
        """Get category name for this scraping source"""
        category = next((c for c in categories if c.id == self.category_id), None)
        return category.name if category else 'Sem Categoria'

def init_data():
    """Initialize sample data for the marketplace"""
    # Create 15 predefined categories
    categories = [
        Category("Eletrônicos", "Smartphones, tablets, computadores e acessórios"),
        Category("Roupas e Moda", "Vestuário masculino, feminino e infantil"),
        Category("Casa e Jardim", "Móveis, decoração e utensílios domésticos"),
        Category("Esportes e Fitness", "Equipamentos esportivos e suplementos"),
        Category("Livros e Educação", "Livros físicos, digitais e materiais educativos"),
        Category("Beleza e Cuidados", "Cosméticos, perfumes e produtos de higiene"),
        Category("Automóveis", "Peças, acessórios e produtos automotivos"),
        Category("Brinquedos e Jogos", "Brinquedos infantis e jogos eletrônicos"),
        Category("Saúde e Bem-estar", "Suplementos, equipamentos médicos"),
        Category("Alimentação", "Alimentos, bebidas e produtos gourmet"),
        Category("Pets", "Produtos para animais de estimação"),
        Category("Ferramentas", "Ferramentas manuais e elétricas"),
        Category("Música e Instrumentos", "Instrumentos musicais e equipamentos de áudio"),
        Category("Arte e Artesanato", "Materiais artísticos e produtos artesanais"),
        Category("Viagem e Turismo", "Bagagens, acessórios de viagem")
    ]
    
    # Create some sample products - empty initially, will be populated via scraping
    products = []
    
    # Create sample scraping sources
    scraping_sources = []
    
    return products, categories, scraping_sources
