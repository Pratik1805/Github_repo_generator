# 🚀 GitHub Repo Creator

This Python script automates the creation of a **new GitHub repository** directly from the command line using the **GitHub REST API**.  

It securely loads a **GitHub Personal Access Token (PAT)** from a `.env` file, takes user input for repository details (name, description, visibility), and then creates the repository on your GitHub account.  

---

## ✅ Features
- Uses **dotenv** to securely store GitHub token.  
- Takes repository details as input (name, description, private/public).  
- Creates repo automatically and prints the repository URL.  
- Handles errors and displays response if the request fails.  

---

## ⚙️ Requirements
- Python 3.x  
- Required packages:  
  - `requests`  
  - `python-dotenv`  

### 📦 Installation
```bash
pip install requests python-dotenv


### 🔑 Setup

    1. Create a .env file in your project directory.

    2. Add your GitHub Personal Access Token (PAT):

        GITHUB_TOKEN=your_personal_access_token_here


### ▶️ Usage

    Run the script:

        python create_repo.py


    You will be asked:

        Repository name

        Repository description (optional)

        Private or Public repo

### Example Output:

    Enter repository name: TestRepo
    Enter repository description (optional): Repo created using Python script
    Do you want the repo private? (yes/no): no

    Repository 'TestRepo' created successfully.

    URL: https://github.com/your-username/TestRepo

### Packages Used

    requests
        – for making API calls

    python-dotenv
        – for loading GitHub token securely
