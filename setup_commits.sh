#!/bin/bash
git init
git add .
git commit -m "Initial commit - Ethereum Wallet Tracker"
git branch -M main
git remote add origin https://github.com/<your-username>/eth-wallet-tracker.git
git push -u origin main
