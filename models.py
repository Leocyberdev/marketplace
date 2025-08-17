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
    
    # Create some sample products to demonstrate the marketplace functionality
    products = [
        Product("Smartphone Samsung Galaxy A54 5G", "Smartphone com tela de 6.4 polegadas, câmera tripla e 128GB de armazenamento", 1299.99, 1, "https://example.com/samsung-a54", "https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?w=400"),
        Product("Notebook Lenovo IdeaPad 3", "Notebook Intel Core i5, 8GB RAM, SSD 256GB, tela 15.6 polegadas", 2499.99, 1, "https://example.com/lenovo-ideapad", "https://images.unsplash.com/photo-1496181133206-80ce9b88a853?w=400"),
        Product("Camiseta Polo Masculina", "Camiseta polo 100% algodão, disponível em várias cores", 89.90, 2, "https://example.com/polo-masculina", "https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?w=400"),
        Product("Tênis Esportivo Nike Air", "Tênis para corrida com tecnologia Air, confortável e durável", 299.99, 4, "https://example.com/nike-air", "https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=400"),
        Product("Mesa de Jantar 6 Lugares", "Mesa de madeira maciça com acabamento premium", 899.99, 3, "https://example.com/mesa-jantar", "https://images.unsplash.com/photo-1586023492125-27b2c045efd7?w=400"),
        Product("Livro: Python para Iniciantes", "Guia completo para aprender programação Python do zero", 59.90, 5, "https://example.com/livro-python", "https://images.unsplash.com/photo-1481627834876-b7833e8f5570?w=400"),
        Product("Perfume Importado Masculino", "Fragrância marcante com notas amadeiradas", 179.99, 6, "https://example.com/perfume-masculino", "https://images.unsplash.com/photo-1541643600914-78b084683601?w=400"),
        Product("Kit Ferramentas 100 Peças", "Kit completo com chaves, alicates e parafusos", 149.99, 12, "https://example.com/kit-ferramentas", "https://images.unsplash.com/photo-1530124566582-a618bc2615dc?w=400"),
        Product("Ração Premium para Cães", "Ração super premium para cães adultos, 15kg", 129.99, 11, "https://example.com/racao-caes", "https://images.unsplash.com/photo-1548199973-03cce0bbc87b?w=400"),
        Product("Violão Clássico Nylon", "Violão acústico com cordas de nylon, ideal para iniciantes", 189.99, 13, "https://example.com/violao-classico", "https://images.unsplash.com/photo-1493225457124-a3eb161ffa5f?w=400")
    ]
    
    # Create sample scraping sources
    scraping_sources = []
    
    return products, categories, scraping_sources
