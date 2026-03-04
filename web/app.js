// Configuration
const API_ENDPOINT = '/api/tech_news_function'; // Update with your Azure Function URL after deployment

// DOM Elements
const searchInput = document.getElementById('searchInput');
const searchBtn = document.getElementById('searchBtn');
const categoryButtons = document.querySelectorAll('.category-btn');
const articlesSection = document.getElementById('articlesSection');
const articlesContainer = document.getElementById('articlesContainer');
const loaderSection = document.getElementById('loaderSection');
const emptyState = document.getElementById('emptyState');

let currentCategory = '';

// Event Listeners
searchBtn.addEventListener('click', handleSearch);
searchInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter') handleSearch();
});

categoryButtons.forEach(btn => {
    btn.addEventListener('click', handleCategoryClick);
});

/**
 * Handle search button click
 */
function handleSearch() {
    const query = searchInput.value.trim();
    if (query) {
        currentCategory = '';
        updateActiveCategory('');
        fetchArticles({ query });
    }
}

/**
 * Handle category button click
 */
function handleCategoryClick(e) {
    const category = e.target.getAttribute('data-category');
    currentCategory = category;
    updateActiveCategory(category);
    searchInput.value = '';
    
    if (category) {
        fetchArticles({ category });
    } else {
        fetchArticles({});
    }
}

/**
 * Update active category button styling
 */
function updateActiveCategory(category) {
    categoryButtons.forEach(btn => {
        if (btn.getAttribute('data-category') === category) {
            btn.classList.add('active');
        } else {
            btn.classList.remove('active');
        }
    });
}

/**
 * Fetch articles from Azure Function
 */
async function fetchArticles(params) {
    try {
        showLoader();
        
        // Build query string
        const queryParams = new URLSearchParams();
        if (params.category) {
            queryParams.append('category', params.category);
        }
        if (params.query) {
            queryParams.append('query', params.query);
        }
        
        const url = `${API_ENDPOINT}?${queryParams.toString()}`;
        
        const response = await fetch(url, {
            method: 'GET',
            headers: {
                'Content-Type': 'application/json'
            }
        });
        
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        
        const data = await response.json();
        
        if (data.articles && data.articles.length > 0) {
            displayArticles(data.articles);
        } else {
            showEmptyState();
        }
    } catch (error) {
        console.error('Error fetching articles:', error);
        showError('Failed to fetch articles. Please check the API endpoint and try again.');
    } finally {
        hideLoader();
    }
}

/**
 * Display articles on the page
 */
function displayArticles(articles) {
    articlesContainer.innerHTML = '';
    
    articles.forEach(article => {
        const card = createArticleCard(article);
        articlesContainer.appendChild(card);
    });
    
    articlesSection.style.display = 'block';
    emptyState.style.display = 'none';
}

/**
 * Create an article card element
 */
function createArticleCard(article) {
    const card = document.createElement('div');
    card.className = 'article-card';
    
    // Format date
    const publishedDate = new Date(article.publishedAt);
    const formattedDate = publishedDate.toLocaleDateString('en-US', {
        year: 'numeric',
        month: 'short',
        day: 'numeric'
    });
    
    // Create card HTML
    card.innerHTML = `
        <h3>
            <a href="${escapeHtml(article.url)}" target="_blank" rel="noopener noreferrer">
                ${escapeHtml(article.title)}
            </a>
        </h3>
        <p class="article-description">${escapeHtml(article.description || 'No description available')}</p>
        <div class="article-meta">
            <span class="article-source">📰 ${escapeHtml(article.source)}</span>
            <span class="article-date">📅 ${formattedDate}</span>
        </div>
    `;
    
    return card;
}

/**
 * Show loader
 */
function showLoader() {
    loaderSection.style.display = 'block';
    articlesSection.style.display = 'none';
    emptyState.style.display = 'none';
}

/**
 * Hide loader
 */
function hideLoader() {
    loaderSection.style.display = 'none';
}

/**
 * Show empty state
 */
function showEmptyState() {
    emptyState.style.display = 'block';
    articlesSection.style.display = 'none';
}

/**
 * Show error message
 */
function showError(message) {
    articlesContainer.innerHTML = `<p style="color: #e74c3c; padding: 20px; text-align: center;">${escapeHtml(message)}</p>`;
    articlesSection.style.display = 'block';
    emptyState.style.display = 'none';
}

/**
 * Escape HTML to prevent XSS
 */
function escapeHtml(text) {
    const map = {
        '&': '&amp;',
        '<': '&lt;',
        '>': '&gt;',
        '"': '&quot;',
        "'": '&#039;'
    };
    return text.replace(/[&<>"']/g, m => map[m]);
}

// Load initial articles on page load
document.addEventListener('DOMContentLoaded', () => {
    fetchArticles({});
});
