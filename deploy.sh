#!/bin/bash

# Compound Interest Calculator - GitHub Deploy Script
# This script automates the git setup and push to GitHub

echo "=================================================="
echo "Compound Interest Calculator - Deploy Script"
echo "Version: 1.0.0"
echo "=================================================="
echo ""

# Check if git is installed
if ! command -v git &> /dev/null; then
    echo "ERROR: Git is not installed or not in PATH"
    echo "Please install Git from https://git-scm.com/"
    exit 1
fi

echo "Step 1/7: Initializing Git repository..."
git init
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to initialize git repository"
    exit 1
fi
echo "✓ Git repository initialized"
echo ""

echo "Step 2/7: Configuring Git user..."
git config user.name "Neehar Arora"
git config user.email "neehar@example.com"
echo "✓ Git user configured"
echo ""

echo "Step 3/7: Staging all files..."
git add .
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to stage files"
    exit 1
fi
echo "✓ All files staged"
echo ""

echo "Step 4/7: Creating initial commit..."
git commit -m "Initial commit: Compound Interest Calculator v1.0.0

- Basic compound interest calculation (A = P(1 + r/n)^(nt))
- Interest earned calculations
- Investment scenario comparison tool
- Year-by-year growth schedule
- Pretty printing utilities for results
- Comprehensive documentation and examples"

if [ $? -ne 0 ]; then
    echo "ERROR: Failed to create commit"
    exit 1
fi
echo "✓ Initial commit created"
echo ""

echo "Step 5/7: Adding GitHub remote..."
git remote add origin https://github.com/NeeharArora/CompoundInterestCalculator.git
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to add remote (may already exist)"
    git remote remove origin 2>/dev/null
    git remote add origin https://github.com/NeeharArora/CompoundInterestCalculator.git
fi
echo "✓ GitHub remote added"
echo ""

echo "Step 6/7: Setting main branch..."
git branch -M main
echo "✓ Main branch set"
echo ""

echo "Step 7/7: Pushing to GitHub..."
git push -u origin main

if [ $? -eq 0 ]; then
    echo ""
    echo "=================================================="
    echo "✓ SUCCESS! Code pushed to GitHub!"
    echo "=================================================="
    echo ""
    echo "Your repository is now available at:"
    echo "https://github.com/NeeharArora/CompoundInterestCalculator"
    echo ""
    echo "Next steps:"
    echo "1. Visit the GitHub link above to verify your code"
    echo "2. To update version later, edit setup.py and run:"
    echo "   git add setup.py"
    echo "   git commit -m 'Version bump: X.X.X'"
    echo "   git push"
    echo ""
else
    echo ""
    echo "=================================================="
    echo "ERROR: Failed to push to GitHub!"
    echo "=================================================="
    echo ""
    echo "Possible issues:"
    echo "1. GitHub authentication failed"
    echo "2. Repository doesn't exist yet (create it on GitHub first)"
    echo "3. No internet connection"
    echo ""
    echo "To fix authentication, use:"
    echo "  git config --global credential.helper wincred"
    echo "  (or use a GitHub personal access token)"
    echo ""
fi

echo ""
echo "Press any key to close this window..."
read -p ""
