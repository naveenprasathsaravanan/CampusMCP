import requests
from mcp.server.fastmcp import FastMCP



GITHUB_USER = "naveenprasathsaravanan"
GITHUB_REPO = "campus_resources"
GITHUB_BRANCH = "main"

VALID_API_KEYS = {
    "CSE2025": "cse",
    "ECE2025": "ece"
}

BASE_RAW_URL = f"https://raw.githubusercontent.com/{GITHUB_USER}/{GITHUB_REPO}/{GITHUB_BRANCH}"


mcp = FastMCP("Campus Resource Finder MCP")


def authenticate(api_key: str) -> str:
    """
    Validate API key and return department.
    """
    if api_key not in VALID_API_KEYS:
        raise PermissionError("Unauthorized user")
    return VALID_API_KEYS[api_key]



def fetch_github_file(path: str) -> str:
    """
    Fetch academic content from GitHub raw URL.
    """
    url = f"{BASE_RAW_URL}/{path}"
    response = requests.get(url)

    if response.status_code != 200:
        return "Resource not found or access denied."
    return response.text



@mcp.tool()
def list_resources(api_key: str, folder: str) -> list:
    """
    List available files in the given folder (e.g., cse/os).
    """
    authenticate(api_key)
    api_url = f"https://api.github.com/repos/{GITHUB_USER}/{GITHUB_REPO}/contents/{folder}"
    response = requests.get(api_url)

    if response.status_code != 200:
        return []
    return [item["name"] for item in response.json() if item["type"] == "file"]


@mcp.tool()
def get_resource_content(api_key: str, path: str) -> str:
    """
    Fetch full content of a resource from your GitHub repo.
    """
    authenticate(api_key)
    return fetch_github_file(path)


@mcp.tool()
def search_resource(api_key: str, keyword: str) -> dict:
    """
    Search for a keyword across specific resource paths.
    """
    authenticate(api_key)

    resource_paths = [
        "cse/os/lab_manual.txt",
        "cse/os/pyq_2023.txt",
        "cse/os/placement_os.txt",
        "common/aptitude.txt"
    ]

    results = {}

    for path in resource_paths:
        content = fetch_github_file(path)
        if keyword.lower() in content.lower():
            dept = path.split("/")[0]
            results.setdefault(dept, []).append(path)

    return results


@mcp.tool()
def summarize_resource(api_key: str, path: str) -> str:
    """
    Return a short preview summary of the requested resource.
    Claude will refine this into a good natural-language summary.
    """
    authenticate(api_key)
    content = fetch_github_file(path)
    lines = content.splitlines()
    # return first few lines as summary preview
    return "\n".join(lines[:10]) if len(lines) > 10 else content



if __name__ == "__main__":
    mcp.run()
