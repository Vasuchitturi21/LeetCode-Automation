import requests

LEETCODE_GRAPHQL_URL = "https://leetcode.com/graphql"

def get_problem_details(title_slug: str):
    """
    Fetches the problem description and starter code for a given LeetCode problem slug.
    """
    query = """
    query questionData($titleSlug: String!) {
        question(titleSlug: $titleSlug) {
            questionId
            title
            titleSlug
            content
            difficulty
            codeSnippets {
                lang
                langSlug
                code
            }
        }
    }
    """
    variables = {"titleSlug": title_slug}
    payload = {
        "query": query,
        "variables": variables
    }
    
    headers = {
        "Content-Type": "application/json",
        "Referer": f"https://leetcode.com/problems/{title_slug}/"
    }
    
    response = requests.post(LEETCODE_GRAPHQL_URL, json=payload, headers=headers)
    if response.status_code == 200:
        data = response.json()
        if "data" in data and data["data"]["question"]:
            return data["data"]["question"]
        else:
            return None
    else:
        response.raise_for_status()

if __name__ == "__main__":
    # Test with a known problem
    problem = get_problem_details("two-sum")
    if problem:
        print(f"Title: {problem['title']}")
        print(f"Difficulty: {problem['difficulty']}")
        print(f"Content Length: {len(problem['content']) if problem['content'] else 0}")
