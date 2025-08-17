import json
import os
from typing import List, Dict, Any
from openai import OpenAI
from models import Product

# Initialize OpenAI client
OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY", "your_openai_api_key_here")
openai_client = OpenAI(api_key=OPENAI_API_KEY)

def search_products_with_ai(query: str, products: List[Product]) -> List[Product]:
    """
    Use AI to intelligently search and rank products based on user query
    """
    if not products:
        return []
    
    try:
        # Prepare product data for AI analysis
        products_data = []
        for product in products:
            products_data.append({
                "id": product.id,
                "name": product.name,
                "description": product.description,
                "price": product.price,
                "category_id": product.category_id
            })
        
        # Create AI prompt for intelligent search
        prompt = f"""
        Analyze the following user search query and rank the products based on relevance.
        Consider semantic similarity, user intent, price preferences, and product features.

        User Query: "{query}"

        Available Products: {json.dumps(products_data)}

        Please return a JSON object with the following structure:
        {{
            "ranked_product_ids": [list of product IDs in order of relevance],
            "search_insights": "brief explanation of the search logic applied"
        }}

        Rank products by relevance to the query, considering:
        1. Direct name matches
        2. Description relevance 
        3. Semantic similarity
        4. Price appropriateness for the query context
        5. Category relevance
        """
        
        # the newest OpenAI model is "gpt-4o" which was released May 13, 2024.
        # do not change this unless explicitly requested by the user
        response = openai_client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": "You are an expert product search and recommendation system. Analyze user queries and rank products intelligently."},
                {"role": "user", "content": prompt}
            ],
            response_format={"type": "json_object"},
            max_tokens=1000
        )
        
        # Parse AI response
        content = response.choices[0].message.content
        if content is None:
            raise Exception("Empty response from AI")
        result = json.loads(content)
        ranked_ids = result.get("ranked_product_ids", [])
        
        # Reorder products based on AI ranking
        product_dict = {p.id: p for p in products}
        ranked_products = []
        
        for product_id in ranked_ids:
            if product_id in product_dict:
                ranked_products.append(product_dict[product_id])
        
        # Add any remaining products not ranked by AI
        remaining_products = [p for p in products if p.id not in ranked_ids]
        ranked_products.extend(remaining_products)
        
        return ranked_products
        
    except Exception as e:
        # Fallback to simple text search if AI fails
        print(f"AI search failed: {str(e)}")
        return fallback_text_search(query, products)

def fallback_text_search(query: str, products: List[Product]) -> List[Product]:
    """
    Fallback text-based search when AI is unavailable
    """
    query_lower = query.lower()
    scored_products = []
    
    for product in products:
        score = 0
        
        # Name matching
        if query_lower in product.name.lower():
            score += 10
        
        # Description matching
        if query_lower in product.description.lower():
            score += 5
        
        # Word matching
        query_words = query_lower.split()
        for word in query_words:
            if word in product.name.lower():
                score += 3
            if word in product.description.lower():
                score += 1
        
        scored_products.append((product, score))
    
    # Sort by score descending
    scored_products.sort(key=lambda x: x[1], reverse=True)
    
    # Return products with score > 0, then remaining products
    relevant_products = [p[0] for p in scored_products if p[1] > 0]
    remaining_products = [p[0] for p in scored_products if p[1] == 0]
    
    return relevant_products + remaining_products

def filter_products_by_criteria(products: List[Product], category_id: int = None, 
                               min_price: float = None, max_price: float = None) -> List[Product]:
    """
    Apply additional filters to search results
    """
    filtered = products
    
    if category_id:
        filtered = [p for p in filtered if p.category_id == category_id]
    
    if min_price is not None:
        filtered = [p for p in filtered if p.price >= min_price]
    
    if max_price is not None:
        filtered = [p for p in filtered if p.price <= max_price]
    
    return filtered

def get_search_suggestions(query: str) -> List[str]:
    """
    Generate search suggestions based on user input using AI
    """
    try:
        prompt = f"""
        Based on the search query "{query}", provide 5 related search suggestions 
        that would be useful for an e-commerce marketplace.
        
        Return as JSON: {{"suggestions": ["suggestion1", "suggestion2", ...]}}
        """
        
        # the newest OpenAI model is "gpt-4o" which was released May 13, 2024.
        # do not change this unless explicitly requested by the user
        response = openai_client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": "You are a search suggestion system for e-commerce."},
                {"role": "user", "content": prompt}
            ],
            response_format={"type": "json_object"},
            max_tokens=200
        )
        
        content = response.choices[0].message.content
        if content is None:
            return []
        result = json.loads(content)
        return result.get("suggestions", [])
        
    except Exception as e:
        print(f"Failed to get suggestions: {str(e)}")
        return []
