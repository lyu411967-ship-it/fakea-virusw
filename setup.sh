#!/bin/bash

git init

git config --global user.name "Your Name"
git config --global user.email "your@email.com"

mkdir -p src

echo "# Fakea Virusw" > README.md

cat <<EOL > .gitignore
node_modules/
.env
dist/
build/
*.log
.vscode/
EOL

git add .
git commit -m "init: project setup"

git branch -M main

git remote remove origin 2>/dev/null
git remote add origin https://github.com/lyu411967-ship-it/fakea-virusw.git

git push -u origin main