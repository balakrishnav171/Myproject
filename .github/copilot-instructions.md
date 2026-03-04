<!-- Copilot Custom Instructions for Tech Innovation News Project -->

## Project Overview
This is a serverless web application (MCP - Minimum Complete Product) that curates cutting-edge technology and innovation news. It uses Azure Functions (Python) for the back-end and a responsive HTML/CSS/JavaScript front-end, with automated CI/CD via GitHub Actions.

## Key Architectural Decisions
- **Back-end:** Azure Functions (consumption plan) - chosen over Logic Apps for superior cost-efficiency (~90% savings)
- **Front-end:** Static HTML/CSS/JavaScript deployed to GitHub Pages
- **API Source:** NewsAPI.org for technology and innovation articles
- **Deployment:** GitHub Actions workflows for automatic CI/CD
- **Code Language:** Python 3.11 for Azure Function, vanilla JavaScript for front-end

## Important Project Files
- `tech_news_function/__init__.py` - Main Azure Function logic
- `tech_news_function/function.json` - Function trigger configuration
- `tech_news_function/requirements.txt` - Python dependencies
- `web/index.html` - Front-end main page
- `web/app.js` - Client-side logic (update API_ENDPOINT after Azure deployment)
- `.github/workflows/` - CI/CD automation workflows
- `README.md` - Complete setup and deployment guide

## Development Notes
1. **Local Testing:**
   - Use `func start` to run Azure Function locally
   - Update API_ENDPOINT in `web/app.js` to `http://localhost:7071/api/tech_news_function`
   - Test with `curl` or the browser

2. **Environment Variables:**
   - `NEWS_API_KEY` - Required for NewsAPI access (get from https://newsapi.org)
   - `AZURE_FUNCTIONAPP_NAME` - Azure Function app name (set in GitHub Secrets)
   - `AZURE_FUNCTIONAPP_PUBLISH_PROFILE` - Azure publish credentials (set in GitHub Secrets)

3. **Deployment:**
   - Push to `main` branch triggers GitHub Actions workflows
   - Azure Function workflow deploys back-end to Azure
   - Pages workflow deploys front-end to GitHub Pages
   - Update `API_ENDPOINT` in `web/app.js` with final Azure Function URL

4. **Cost Optimization:**
   - Free tier covers up to 1M executions + 400K GB-seconds per month
   - Estimated monthly cost for typical usage: $0-0.20

## Future Enhancement Categories
- **Summarization:** OpenAI API for article summaries
- **User Features:** Authentication, bookmarking, personalized feeds
- **Data Sources:** Multiple RSS feeds, aggregated news sources
- **Analytics:** Trending topics, interactive charts, recommendations

## Code Quality Guidelines
- Validate and escape user inputs (especially in front-end)
- Store sensitive keys in environment variables only
- Handle API errors gracefully with user-friendly messages
- Keep API responses lightweight (< 5KB per article)
- Test locally before pushing to GitHub

## Deployment Checklist
- [ ] Get NewsAPI key from https://newsapi.org
- [ ] Create Azure resource group and function app (consumption plan)
- [ ] Set NEWS_API_KEY in Azure
- [ ] Create GitHub Secrets: AZURE_FUNCTIONAPP_NAME, AZURE_FUNCTIONAPP_PUBLISH_PROFILE, NEWS_API_KEY
- [ ] Push to `main` branch to trigger workflows
- [ ] Verify Azure Function deployment
- [ ] Update API_ENDPOINT in `web/app.js` with Azure URL
- [ ] Enable GitHub Pages in repository settings
- [ ] Test front-end at GitHub Pages URL

## Useful Commands
```bash
# Local development
func start
python -m http.server 8000 --directory web

# Azure CLI
az login
az functionapp config appsettings set --name <app> --resource-group <rg> --settings NEWS_API_KEY="<key>"
az functionapp cors add --name <app> --resource-group <rg> --allowed-origins '*'

# Git
git add .
git commit -m "message"
git push origin main
```

---
Last Updated: March 2026
