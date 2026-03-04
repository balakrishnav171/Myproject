import azure.functions as func
import requests
import json
import os
from datetime import datetime, timedelta, timezone


CATEGORY_MAP = {
    "ai": '"artificial intelligence" OR "machine learning" OR "generative AI"',
    "robotics": '"robotics" OR "autonomous systems" OR "humanoid robot"',
    "green-tech": '"green technology" OR "clean energy" OR "renewable energy"',
    "space": '"space exploration" OR "space technology" OR "satellite"',
    "biotech": '"biotechnology" OR "genomics" OR "bioengineering"',
    "quantum": '"quantum computing" OR "quantum technology"',
    "innovation": '"technology innovation" OR "emerging technology"'
}

DEFAULT_QUERY = '"technology innovation" OR "emerging technology"'


def _json_response(payload: dict, status_code: int = 200) -> func.HttpResponse:
    return func.HttpResponse(
        json.dumps(payload),
        status_code=status_code,
        mimetype="application/json",
        headers={
            "Access-Control-Allow-Origin": "*",
            "Access-Control-Allow-Methods": "GET, OPTIONS",
            "Access-Control-Allow-Headers": "Content-Type",
        },
    )


def _pick_query(category: str, search_query: str) -> str:
    if search_query:
        return search_query.strip()
    if category:
        return CATEGORY_MAP.get(category.lower().strip(), category.strip())
    return DEFAULT_QUERY


def _normalize_article(article: dict) -> dict | None:
    title = article.get("title") or ""
    url = article.get("url") or ""

    # Drop invalid/placeholder rows to keep UI quality high.
    if not title or title == "[Removed]" or not url:
        return None

    description = article.get("description") or ""
    if len(description) > 200:
        description = description[:197] + "..."

    return {
        "title": title,
        "description": description,
        "url": url,
        "source": (article.get("source") or {}).get("name", "Unknown"),
        "publishedAt": article.get("publishedAt", ""),
    }


def _fetch_everything(api_key: str, query: str, page_size: int) -> tuple[list[dict], str]:
    now = datetime.now(timezone.utc)
    from_date = (now - timedelta(days=21)).strftime("%Y-%m-%d")

    params = {
        "q": query,
        "searchIn": "title,description",
        "language": "en",
        "sortBy": "publishedAt",
        "from": from_date,
        "pageSize": page_size,
        "apiKey": api_key,
    }
    headers = {"User-Agent": "tech-innovation-news-app/1.0"}

    response = requests.get(
        "https://newsapi.org/v2/everything",
        headers=headers,
        params=params,
        timeout=15,
    )
    response.raise_for_status()

    data = response.json()
    if data.get("status") != "ok":
        raise ValueError(data.get("message", "NewsAPI returned an error"))

    normalized = []
    for raw in data.get("articles", []):
        article = _normalize_article(raw)
        if article:
            normalized.append(article)

    return normalized[:5], "everything"


def _fetch_headlines_fallback(api_key: str) -> tuple[list[dict], str]:
    params = {
        "country": "us",
        "category": "technology",
        "pageSize": 20,
        "apiKey": api_key,
    }
    headers = {"User-Agent": "tech-innovation-news-app/1.0"}

    response = requests.get(
        "https://newsapi.org/v2/top-headlines",
        headers=headers,
        params=params,
        timeout=15,
    )
    response.raise_for_status()

    data = response.json()
    if data.get("status") != "ok":
        raise ValueError(data.get("message", "NewsAPI returned an error"))

    normalized = []
    for raw in data.get("articles", []):
        article = _normalize_article(raw)
        if article:
            normalized.append(article)

    return normalized[:5], "top-headlines-fallback"


def main(req: func.HttpRequest) -> func.HttpResponse:
    """
    HTTP-triggered Azure Function to fetch technology and innovation news articles.
    
    Query parameters:
    - category: Technology category (ai, robotics, green-tech, space, biotech, quantum, innovation)
    - query: Free-text search query
    
    Returns:
    - JSON response with top 5 articles containing title, description, url, source, and publishedAt
    """
    
    try:
        if req.method == "OPTIONS":
            return _json_response({}, 204)

        category = req.params.get("category", "")
        search_query = req.params.get("query", "")
        news_query = _pick_query(category, search_query)

        api_key = os.getenv("NEWS_API_KEY")
        if not api_key:
            return _json_response({"error": "NEWS_API_KEY not configured"}, 500)

        page_size_raw = req.params.get("pageSize", "20")
        try:
            page_size = max(5, min(int(page_size_raw), 50))
        except ValueError:
            page_size = 20

        articles, endpoint = _fetch_everything(api_key, news_query, page_size)

        # Fallback improves reliability for generic "all" view when search is sparse.
        if not articles and not search_query:
            articles, endpoint = _fetch_headlines_fallback(api_key)

        return _json_response(
            {
                "articles": articles,
                "total": len(articles),
                "query": news_query,
                "sourceEndpoint": endpoint,
                "generatedAt": datetime.now(timezone.utc).isoformat(),
            }
        )

    except requests.exceptions.RequestException as e:
        return _json_response({"error": f"API request failed: {str(e)}"}, 500)
    except ValueError as e:
        return _json_response({"error": f"NewsAPI error: {str(e)}"}, 500)
    except Exception as e:
        return _json_response({"error": f"Internal server error: {str(e)}"}, 500)
