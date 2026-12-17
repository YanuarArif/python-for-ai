# ⁡⁣⁢⁢Packages tutorial⁡
'''
⁡⁢⁢⁢What are packages?
Packages are collections of Python code that solve specific problems:

> requests - Download web pages and data
> pandas - Work with spreadsheets and data
> numpy - Fast mathematical operations
> openai - Connect to AI models
> beautifulsoup4 - Extract data from websites

Each package is like a toolbox with specialized tools for a specific job.⁡
'''

# ⁡⁢⁢⁣Cara install packages, contoh: pip install requests⁡. (pastikan berada di (.venv))

import requests

# Ambil halaman web
response = requests.get("https://github.com/")
print(response.status_code) # Akan print code 200