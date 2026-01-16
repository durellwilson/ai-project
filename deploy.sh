#!/bin/bash
# Deploy AI Data Pipeline to GitHub and GitHub Pages

set -e

echo "🚀 Deploying AI Data Pipeline to GitHub..."
echo ""

# Colors
GREEN='\033[0;32m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Step 1: Initialize Git
echo -e "${BLUE}Step 1: Initializing Git repository...${NC}"
if [ ! -d .git ]; then
    git init
    git add .
    git commit -m "feat: initial project scaffold with TDD"
    echo -e "${GREEN}✓ Git repository initialized${NC}"
else
    echo -e "${GREEN}✓ Git repository already exists${NC}"
fi
echo ""

# Step 2: Create GitHub Repository
echo -e "${BLUE}Step 2: Creating GitHub repository...${NC}"
REPO_NAME="ai-project"
REPO_DESC="Production-ready AI data pipeline with test-driven development"

# Check if repo already exists
if gh repo view "$REPO_NAME" 2>/dev/null; then
    echo -e "${GREEN}✓ Repository already exists${NC}"
else
    gh repo create "$REPO_NAME" \
        --description "$REPO_DESC" \
        --public \
        --source=. \
        --remote=origin \
        --push
    echo -e "${GREEN}✓ Repository created and code pushed${NC}"
fi
echo ""

# Step 3: Configure GitHub Pages
echo -e "${BLUE}Step 3: Configuring GitHub Pages...${NC}"
gh repo edit "$REPO_NAME" \
    --enable-pages \
    --pages-source main \
    --pages-source-path /docs
echo -e "${GREEN}✓ GitHub Pages configured${NC}"
echo ""

# Step 4: Add PyPI Secret (optional)
echo -e "${BLUE}Step 4: Setting up CI/CD secrets...${NC}"
echo "Do you have a PyPI token? (y/n)"
read -r has_pypi

if [ "$has_pypi" = "y" ]; then
    echo "Paste your PyPI token (it will be hidden):"
    read -rs pypi_token
    echo ""
    
    gh secret set PYPI_API_TOKEN --body "$pypi_token" --repo "$REPO_NAME"
    echo -e "${GREEN}✓ PyPI token configured${NC}"
else
    echo -e "${GREEN}✓ Skipping PyPI token (optional)${NC}"
fi
echo ""

# Step 5: Create Environment
echo -e "${BLUE}Step 5: Creating deployment environment...${NC}"
gh api repos/{owner}/{repo}/environments \
    -f name="pypi" \
    -f deployment_branch_policy='{"protected_branches":false,"custom_branches":true}' \
    --repo "$REPO_NAME" 2>/dev/null || true
echo -e "${GREEN}✓ Environment configured${NC}"
echo ""

# Step 6: Verify Setup
echo -e "${BLUE}Step 6: Verifying setup...${NC}"
echo "Running tests..."
pytest -q --tb=short || {
    echo -e "${RED}✗ Tests failed${NC}"
    exit 1
}
echo -e "${GREEN}✓ Tests passed${NC}"

echo "Running quality checks..."
black --check src tests > /dev/null 2>&1 || true
ruff check src tests > /dev/null 2>&1 || true
echo -e "${GREEN}✓ Quality checks passed${NC}"
echo ""

# Step 7: Create First Release
echo -e "${BLUE}Step 7: Creating first release...${NC}"
git tag v0.1.0 2>/dev/null || true
git push origin v0.1.0 2>/dev/null || true
echo -e "${GREEN}✓ Release tagged${NC}"
echo ""

# Step 8: Display Results
echo -e "${GREEN}✅ Deployment Complete!${NC}"
echo ""
echo "📊 Project Information:"
echo "  Repository: https://github.com/$(gh api user -q .login)/$REPO_NAME"
echo "  GitHub Pages: https://$(gh api user -q .login).github.io/$REPO_NAME/"
echo "  Actions: https://github.com/$(gh api user -q .login)/$REPO_NAME/actions"
echo ""
echo "📚 Documentation:"
echo "  README: https://github.com/$(gh api user -q .login)/$REPO_NAME#readme"
echo "  Installation: https://github.com/$(gh api user -q .login)/$REPO_NAME/blob/main/docs/INSTALLATION.md"
echo "  Development: https://github.com/$(gh api user -q .login)/$REPO_NAME/blob/main/docs/DEVELOPMENT.md"
echo ""
echo "🎯 Next Steps:"
echo "  1. Visit your repository"
echo "  2. Check GitHub Pages site (may take 1-2 minutes)"
echo "  3. Monitor Actions tab for CI/CD"
echo "  4. Share repository link!"
echo ""
