from github import Github, GithubException
from typing import Optional, List, Dict
import httpx


class GitHubService:
    """Service for interacting with GitHub API"""

    def __init__(self, token: str):
        self.github = Github(token)
        self.token = token

    async def validate_repo_access(self, repo_name: str) -> bool:
        """Validate that we can access the repository"""
        try:
            repo = self.github.get_repo(repo_name)
            return repo is not None
        except GithubException:
            return False

    async def get_repo_info(self, repo_name: str) -> Optional[Dict]:
        """Get repository information"""
        try:
            repo = self.github.get_repo(repo_name)
            return {
                "name": repo.name,
                "full_name": repo.full_name,
                "description": repo.description,
                "language": repo.language,
                "default_branch": repo.default_branch,
                "url": repo.html_url
            }
        except GithubException:
            return None

    async def list_issues(self, repo_name: str, state: str = "open") -> List[Dict]:
        """List issues in a repository"""
        try:
            repo = self.github.get_repo(repo_name)
            issues = repo.get_issues(state=state)
            return [
                {
                    "number": issue.number,
                    "title": issue.title,
                    "body": issue.body,
                    "state": issue.state,
                    "labels": [label.name for label in issue.labels],
                    "created_at": issue.created_at.isoformat(),
                    "url": issue.html_url
                }
                for issue in issues[:50]  # Limit to 50 issues
            ]
        except GithubException:
            return []

    async def get_issue(self, repo_name: str, issue_number: int) -> Optional[Dict]:
        """Get a specific issue"""
        try:
            repo = self.github.get_repo(repo_name)
            issue = repo.get_issue(issue_number)
            return {
                "number": issue.number,
                "title": issue.title,
                "body": issue.body,
                "state": issue.state,
                "labels": [label.name for label in issue.labels],
                "created_at": issue.created_at.isoformat(),
                "url": issue.html_url
            }
        except GithubException:
            return None

    async def create_pull_request(
        self,
        repo_name: str,
        title: str,
        body: str,
        head: str,
        base: str = "main"
    ) -> Optional[str]:
        """Create a pull request"""
        try:
            repo = self.github.get_repo(repo_name)
            pr = repo.create_pull(
                title=title,
                body=body,
                head=head,
                base=base
            )
            return pr.html_url
        except GithubException as e:
            print(f"Error creating PR: {e}")
            return None

    async def clone_repo(self, repo_name: str, destination: str) -> bool:
        """Clone a repository using git command"""
        import subprocess
        try:
            # Use token authentication for private repos
            repo_url = f"https://{self.token}@github.com/{repo_name}.git"
            subprocess.run(
                ["git", "clone", repo_url, destination],
                check=True,
                capture_output=True
            )
            return True
        except subprocess.CalledProcessError:
            return False
