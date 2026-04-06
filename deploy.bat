@echo off
REM Compound Interest Calculator - GitHub Deploy Script (Windows)

setlocal enabledelayedexpansion

echo ==================================================
echo Compound Interest Calculator - Deploy Script
echo Version: 1.0.0
echo ==================================================
echo.

REM Check if git is installed
where git >nul 2>nul
if %errorlevel% neq 0 (
    echo ERROR: Git is not installed or not in PATH
    echo Please install Git from https://git-scm.com/
    pause
    exit /b 1
)

echo Step 1/7: Initializing Git repository...
call git init
if %errorlevel% neq 0 (
    echo ERROR: Failed to initialize git repository
    pause
    exit /b 1
)
echo √ Git repository initialized
echo.

echo Step 2/7: Configuring Git user...
call git config user.name "Neehar Arora"
call git config user.email "neehar@example.com"
echo √ Git user configured
echo.

echo Step 3/7: Staging all files...
call git add .
if %errorlevel% neq 0 (
    echo ERROR: Failed to stage files
    pause
    exit /b 1
)
echo √ All files staged
echo.

echo Step 4/7: Creating initial commit...
call git commit -m "Initial commit: Compound Interest Calculator v1.0.0"
if %errorlevel% neq 0 (
    echo ERROR: Failed to create commit
    pause
    exit /b 1
)
echo √ Initial commit created
echo.

echo Step 5/7: Adding GitHub remote...
call git remote add origin https://github.com/NeeharArora/CompoundInterestCalculator.git
if %errorlevel% neq 0 (
    echo Attempting to fix remote configuration...
    call git remote remove origin 2>nul
    call git remote add origin https://github.com/NeeharArora/CompoundInterestCalculator.git
)
echo √ GitHub remote added
echo.

echo Step 6/7: Setting main branch...
call git branch -M main
echo √ Main branch set
echo.

echo Step 7/7: Pushing to GitHub...
call git push -u origin main

if %errorlevel% equ 0 (
    echo.
    echo ==================================================
    echo √ SUCCESS! Code pushed to GitHub!
    echo ==================================================
    echo.
    echo Your repository is now available at:
    echo https://github.com/NeeharArora/CompoundInterestCalculator
    echo.
    echo Next steps:
    echo 1. Visit the GitHub link above to verify your code
    echo 2. To update version later, edit setup.py and run:
    echo    git add setup.py
    echo    git commit -m "Version bump: X.X.X"
    echo    git push
    echo.
) else (
    echo.
    echo ==================================================
    echo ERROR: Failed to push to GitHub!
    echo ==================================================
    echo.
    echo Possible issues:
    echo 1. GitHub authentication failed
    echo 2. Repository doesn't exist yet (create it on GitHub first^)
    echo 3. No internet connection
    echo.
    echo To fix authentication:
    echo - Use GitHub Desktop app, or
    echo - Generate a Personal Access Token on GitHub
    echo.
)

echo.
pause
