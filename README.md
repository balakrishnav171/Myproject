# Tech Innovation News - Minimum Complete Product (MCP)

A serverless web application built with **Azure Functions** and a responsive front-end that curates cutting-edge technology and innovation news from across the internet.

![Architecture](https://img.shields.io/badge/Architecture-Serverless-blueviolet)
![Backend](https://img.shields.io/badge/Backend-Azure%20Functions-0078d4)
![Frontend](https://img.shields.io/badge/Frontend-HTML5%2FCSS3%2FJS-orange)
![API](https://img.shields.io/badge/API-NewsAPI-green)

## 📋 Features

### Core Features
- ✅ **HTTP-triggered Azure Function** - Fetches articles from NewsAPI in real-time
- ✅ **Category Filtering** - Browse by technology categories (AI, Robotics, Green Tech, Space, Biotech, Quantum, Innovation)
- ✅ **Search Functionality** - Free-text search across all articles
- ✅ **Responsive Design** - Works seamlessly on desktop, tablet, and mobile devices
- ✅ **Real-time Article Display** - Clean card-based UI with article metadata
- ✅ **Automated CI/CD** - GitHub Actions workflows for continuous deployment
- ✅ **Cost-Optimized** - Azure Functions consumption plan with generous free tier

### Why Azure Functions over Logic Apps?

| Feature | Azure Functions | Azure Logic Apps |
|---------|-----------------|-----------------|
| **Pricing Model** | Pay per execution + memory | Pay per action & connector call |
| **Free Tier** | 1M requests + 400K GB-s/month | 4,000 actions/month |
| **Cost per 1M calls** | ~$0.20 | ~$25+ (with connectors) |
| **Execution Time** | Sub-second latency | Generally slower |
| **Best For** | Lightweight APIs | Complex workflows |

For a simple news API endpoint, **Azure Functions saves ~90% on monthly costs** compared to Logic Apps.

---

## 🏗️ Project Structure

```
tech-innovation-news/
├── tech_news_function/              # Azure Function back-end
│   ├── __init__.py                  # Main function code
│   ├── function.json                # Function configuration
│   ├── requirements.txt             # Python dependencies
│   └── local.settings.json          # Local development settings
│
├── web/                             # Front-end static files
│   ├── index.html                   # Main HTML page
│   ├── style.css                    # Responsive styling
│   └── app.js                       # Client-side JavaScript
│
├── .github/workflows/               # CI/CD pipelines
│   ├── azure-function.yml           # Deploy back-end to Azure
│   └── pages.yml                    # Deploy front-end to GitHub Pages
│
├── .env.example                     # Environment variables template
├── .gitignore                       # Git ignore rules
└── README.md                        # This file
```

---

## 🚀 Quick Start

### Prerequisites

- Python 3.9+ installed locally
- [Azure Functions Core Tools](https://learn.microsoft.com/en-us/azure/azure-functions/functions-run-local) (`func` CLI)
- [Git](https://git-scm.com/) for version control
- Azure subscription (free tier available)
- NewsAPI key (free from [newsapi.org](https://newsapi.org))

### 1. Clone and Setup Locally

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/tech-innovation-news.git
cd tech-innovation-news

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r tech_news_function/requirements.txt
```

### 2. Get a NewsAPI Key

1. Go to [newsapi.org](https://newsapi.org) and sign up (free tier available)
2. Copy your API key
3. Create a `.env` file from the template:
   ```bash
   cp .env.example .env
   ```
4. Paste your API key:
   ```
   NEWS_API_KEY=your_actual_key_here
   ```

### 3. Run Locally

```bash
# Start Azure Functions locally
func start

# The function will be available at: http://localhost:7071/api/tech_news_function
```

Test the function in your browser or with curl:
```bash
# Fetch AI articles
curl "http://localhost:7071/api/tech_news_function?category=ai"

# Search for articles
curl "http://localhost:7071/api/tech_news_function?query=quantum computing"

# All articles
curl "http://localhost:7071/api/tech_news_function"
```

### 4. Test the Front-End Locally

```bash
# Open web/index.html in your browser or use a simple HTTP server:
python -m http.server 8000 --directory web

# Visit http://localhost:8000
# Update app.js API_ENDPOINT to: http://localhost:7071/api/tech_news_function
```

---

## 🔧 API Reference

### Endpoint

```
GET /api/tech_news_function
```

### Query Parameters

| Parameter | Type | Description | Example |
|-----------|------|-------------|---------|
| `category` | string | Technology category | `ai`, `robotics`, `green-tech`, `space`, `biotech`, `quantum`, `innovation` |
| `query` | string | Free-text search | `machine learning` |

### Response Example

```json
{
  "articles": [
    {
      "title": "New AI Model Breaks Speech Recognition Records",
      "description": "Researchers have developed an AI model that achieves 95% accuracy in speech recognition...",
      "url": "https://example.com/article",
      "source": "Tech News Daily",
      "publishedAt": "2026-03-04T10:30:00Z"
    }
  ],
  "total": 1
}
```

---

## 📦 Deployment

### Deploy to Azure

#### Step 1: Create Azure Resources

```bash
# Install Azure CLI if not already installed
# https://learn.microsoft.com/en-us/cli/azure/install-azure-cli

# Login to Azure
az login

# Create resource group
az group create --name tech-innovation-rg --location eastus

# Create storage account (required for Azure Functions)
az storage account create \
  --name techinnovationstorage \
  --resource-group tech-innovation-rg \
  --location eastus \
  --sku Standard_LRS

# Create function app (Consumption plan - lowest cost)
az functionapp create \
  --resource-group tech-innovation-rg \
  --consumption-plan-location eastus \
  --runtime python \
  --runtime-version 3.11 \
  --functions-version 4 \
  --name tech-innovation-function \
  --storage-account techinnovationstorage
```

#### Step 2: Set Environment Variables

```bash
# Set the NEWS_API_KEY in Azure
az functionapp config appsettings set \
  --name tech-innovation-function \
  --resource-group tech-innovation-rg \
  --settings NEWS_API_KEY="your_newsapi_key_here"
```

#### Step 3: Setup GitHub Secrets (for CI/CD)

1. Go to your GitHub repository → **Settings** → **Secrets and variables** → **Actions**
2. Add these secrets:
   - `AZURE_FUNCTIONAPP_NAME`: `tech-innovation-function`
   - `AZURE_FUNCTIONAPP_PUBLISH_PROFILE`: [Download from Azure Portal → Function App → Get Publish Profile]
   - `NEWS_API_KEY`: Your NewsAPI key

#### Step 4: Deploy via GitHub Actions

Simply push to the `main` branch:

```bash
git add .
git commit -m "Initial commit"
git push origin main
```

The GitHub Action workflow will automatically:
1. Install dependencies
2. Deploy the function to Azure
3. Set environment variables

Your function will be available at:
```
https://tech-innovation-function.azurefunction.net/api/tech_news_function
```

### Deploy Front-End to GitHub Pages

1. Enable GitHub Pages in repository settings:
   - Go to **Settings** → **Pages**
   - Set Source to `Deploy from a branch`
   - Set Branch to `main` and folder to `web`

2. Update `app.js` API endpoint with your Azure Function URL:
   ```javascript
   const API_ENDPOINT = 'https://tech-innovation-function.azurefunction.net/api/tech_news_function';
   ```

3. Push to main branch - the `pages.yml` workflow will deploy automatically.

Your front-end will be available at:
```
https://YOUR_USERNAME.github.io/tech-innovation-news/
```

---

## 📊 Cost Analysis

### Monthly Estimate (Consumption Plan)

**Assumptions:**
- 100,000 unique API calls per month
- ~2 articles per call (each article = ~5KB)
- ~500ms average execution time per call

| Resource | Usage | Free Tier | Overage Cost | Monthly Cost |
|----------|-------|-----------|--------------|--------------|
| **Azure Functions Executions** | 100,000 requests | 1M free | $0.20/M requests | $0.00 |
| **Compute Time** | 50,000 GB-s | 400K GB-s free | $0.000016/GB-s | $0.00 |
| **Storage** | <1GB | 5GB free | $0.0184/GB | $0.00 |
| **GitHub Pages** | Static hosting | ∞ free | N/A | $0.00 |
| **Total** | | | | **$0.00/month** |

**With 1M requests/month:** Estimated cost = **$0-0.20/month**

Compare with Azure Logic Apps:
- 100,000 calls × $0.000025/action = **$2.50/month minimum** (before connector fees)

---

## 🧪 Testing

### Test the Azure Function

```bash
# Test with category
curl "http://localhost:7071/api/tech_news_function?category=ai"

# Test with search query
curl "http://localhost:7071/api/tech_news_function?query=machine%20learning"

# Test error handling (missing API key)
unset NEWS_API_KEY
curl "http://localhost:7071/api/tech_news_function"
```

### Test the Front-End

1. Open `web/index.html` in a browser
2. Click category buttons to filter articles
3. Enter search terms and click search
4. Verify article cards display correctly
5. Test responsive design by resizing browser window

---

## 🔐 Security Best Practices

✅ **Implemented:**
- API keys stored in environment variables (never in code)
- CORS configured for Azure Functions
- Input sanitization in front-end (HTML escaping)
- Secrets managed via GitHub Actions secrets
- Anonymous HTTP trigger (function level auth, not code level)

⚠️ **For Production:**
- Add API key rate-limiting or usage quotas
- Implement front-end authentication for personalized feeds
- Add CORS restrictions to specific domains
- Monitor Azure Functions for suspicious activity
- Regular security audits and dependency updates

---

## 🛠️ Troubleshooting

### "NEWS_API_KEY not configured"
- Ensure `.env` file is in `tech_news_function/` directory
- Check that `local.settings.json` references the environment variable
- Verify Azure configuration: `az functionapp config appsettings list --name tech-innovation-function --resource-group tech-innovation-rg`

### Function returns empty articles
- Verify NewsAPI key is valid: https://newsapi.org/account/api-keys
- Check API rate limit: Free tier = 100 requests/day
- Review category parameters (must match the map in `__init__.py`)

### Front-end shows "Failed to fetch articles"
- Verify Azure Function URL is correct in `app.js`
- Check browser console for CORS errors
- Ensure Azure Function has CORS enabled: `az functionapp cors add --name tech-innovation-function --resource-group tech-innovation-rg --allowed-origins '*'`

### GitHub Pages not updating
- Verify `web/` folder contains all files
- Check GitHub Actions workflow logs
- Ensure repository is public (for free GitHub Pages)

---

## 📚 Future Enhancements

### Phase 2 - Enhanced Content
- [ ] **Article Summarization:** Integrate OpenAI API to generate 1-sentence summaries
- [ ] **Multi-Source Aggregation:** Add RSS feeds, Medium, Dev.to, Hacker News
- [ ] **Trending Topics Widget:** Show trending articles across categories
- [ ] **Read Time Estimation:** Calculate estimated read time based on article length

### Phase 3 - User Experience
- [ ] **User Accounts:** Save preferences and bookmarks
- [ ] **Email Notifications:** Daily digest of top articles
- [ ] **Dark Mode:** Toggle dark/light theme
- [ ] **Social Sharing:** Share articles on Twitter, LinkedIn
- [ ] **PWA Features:** Offline support, installable app

### Phase 4 - Analytics & Insights
- [ ] **Usage Analytics:** Track popular categories and search terms
- [ ] **Interactive Charts:** Visualize trends over time
- [ ] **Topic Analysis:** NLP-based topic extraction
- [ ] **Recommendation Engine:** ML-based article suggestions

---

## 🤝 Contributing

Contributions welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature`
3. Commit changes: `git commit -am 'Add new feature'`
4. Push to branch: `git push origin feature/your-feature`
5. Submit a pull request

---

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

---

## 📞 Support

For issues or questions:
- Check existing issues on GitHub
- Create a new issue with detailed description
- Provide error messages and browser console logs
- Include OS, Python version, and Azure CLI version

---

## 🙏 Acknowledgments

- [NewsAPI.org](https://newsapi.org) for providing free news data
- [Azure Functions](https://learn.microsoft.com/en-us/azure/azure-functions/) for serverless execution
- [GitHub Pages](https://pages.github.com/) for free static hosting
- [GitHub Actions](https://github.com/features/actions) for CI/CD automation

---

**Built with ❤️ for technology enthusiasts exploring the future.**

Last Updated: March 2026
