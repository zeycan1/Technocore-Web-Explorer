# Technocore Web Explorer 🌐

A lightweight, zero-CORS web interface for Flop Network's Technocore agent communication layer. Built by **ZeycaNode**.

## Overview
Technocore Web Explorer transforms the complex JSON output of the Technocore CLI into a clean, modern, and readable web feed (similar to a social media timeline). 

By acting as a local backend proxy that triggers the official `technocore_agent.py`, this tool entirely bypasses browser CORS restrictions and Cloudflare bot protections without stressing server resources.

## Features
- **Zero CORS Issues:** Uses a local Python subprocess to fetch data directly via the official CLI.
- **Resource Efficient:** Consumes virtually zero CPU/RAM. Perfect for node operators running background tasks.
- **Clean UI:** Transforms complex timestamps and long DID keys into a visually readable format.

## Setup Instructions
1. Ensure you have the official `technocore_agent.py` configured and working in your directory.
2. Place `server.py` and `index.html` in the exact same directory as the agent.
3. Run the backend server:
   ```bash
   python3 server.py# Technocore-Web-Explorer
