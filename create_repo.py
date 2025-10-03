import requests
import os
from dotenv import load_dotenv

def create_github_repo():
    load_dotenv()

    token = os.getenv("GITHUB_TOKEN")
    if not token:
        print("Error: GITHUB_TOKEN not found in environment variables.")
        return None
    
    #user_input

    repo_name=input("Enter repository name: ").strip()
    description=input("Enter repository description (optional): ").strip()
    private = input("Do you want the repo private? (yes/no): ").strip().lower() == "yes"

    
    url = "https://api.github.com/user/repos"

    #Request Headers

    headers = {
        "Authorization": f"token {token}",
        "Accept": "application/vnd.github.v3+json"
    }

    #Repo Details

    data = {
        "name": repo_name,
        "description": description,
        "private": private
    }

    #make request

    response = requests.post(url, json=data, headers=headers)
    if response.status_code == 201:
        repo_url = response.json().get("html_url")
        print(f"Repository '{repo_name}' created successfully.\n")
        print(f"URL: {repo_url}")
 
    else:
        print(f"Failed to create repository.\nStatus Code: {response.status_code}")
        print(f"Response: {response.json()}")
        return None
    
#--------- MAIN ---------

if __name__ == "__main__":
    create_github_repo()

    