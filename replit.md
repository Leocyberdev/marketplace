# Overview

This is a Flask-based AI-powered marketplace application that allows users to search for products using intelligent search capabilities and administrators to manage products through web scraping. The application features a dual interface: a public storefront for customers and an admin panel for managing products, categories, and scraping sources. The core functionality includes AI-enhanced product search using OpenAI's API and automated product data extraction from affiliate websites.

## Recent Changes (2024-08-17)
- Fixed server errors related to undefined `moment()` function in dashboard template
- Corrected JavaScript errors for null element references in product view toggles
- Added sample products to demonstrate marketplace functionality with images from Unsplash
- Enhanced scraping system to create demonstration products when automatic extraction fails
- Resolved type checking errors in Python code for better reliability
- Successfully implemented OpenAI API integration for intelligent product search

# User Preferences

Preferred communication style: Simple, everyday language.

# System Architecture

## Frontend Architecture
- **Template Engine**: Jinja2 templates with Bootstrap-based responsive design
- **Styling**: Custom CSS with Bootstrap dark theme integration and Font Awesome icons
- **JavaScript**: Vanilla JavaScript for interactive features like search enhancements, form validation, and admin functionality
- **UI Components**: Modal dialogs, dropdown menus, responsive cards, and dynamic filtering

## Backend Architecture
- **Web Framework**: Flask with session-based authentication
- **Application Structure**: Modular design with separate modules for models, scraping, AI search, and main application logic
- **Routing**: Role-based routing with admin and customer views
- **Session Management**: Flask sessions for user authentication and role management

## Data Storage
- **Data Models**: In-memory Python classes (Product, Category, ScrapingSource) with auto-incrementing IDs
- **Data Persistence**: Currently uses in-memory storage without database persistence
- **Data Initialization**: Bootstrap data loaded through init_data() function

## Authentication & Authorization
- **Authentication Method**: Simple credential-based login system
- **User Roles**: Two-tier system with admin (username: 'admin', password: 'admin123') and customer roles
- **Session Security**: Session-based state management with configurable secret keys

## AI Integration
- **Search Enhancement**: OpenAI API integration for intelligent product search and ranking
- **Search Logic**: Semantic similarity matching, user intent analysis, and context-aware product recommendations
- **Prompt Engineering**: Structured prompts for product analysis and relevance scoring

## Web Scraping System
- **Content Extraction**: Dual approach using trafilatura for clean text extraction and BeautifulSoup for HTML parsing
- **Data Sources**: Configurable affiliate URL scraping with category association
- **Error Handling**: Comprehensive logging and exception handling for scraping operations

# External Dependencies

## APIs & Services
- **OpenAI API**: GPT models for intelligent product search and ranking functionality
- **HTTP Requests**: External website content fetching for scraping operations

## Python Libraries
- **Flask**: Web framework and session management
- **OpenAI**: Official OpenAI Python client for AI functionality
- **BeautifulSoup4**: HTML parsing and content extraction
- **Trafilatura**: Clean text extraction from web content
- **Requests**: HTTP client for web scraping operations

## Frontend Dependencies
- **Bootstrap**: CSS framework with dark theme variant from Replit CDN
- **Font Awesome**: Icon library for UI elements
- **JavaScript**: Native browser APIs for interactive functionality

## Development & Deployment
- **WSGI Middleware**: ProxyFix for handling reverse proxy headers
- **Environment Variables**: Configuration through environment variables for API keys and secrets
- **Logging**: Python's built-in logging module for debugging and monitoring