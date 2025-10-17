import requests


class GitHubClient:
    def __init__(self, github_token):
        self.github_token = github_token
        self.session = requests.Session()
        self.session.headers.update({
            'Authorization': f'Bearer {self.github_token}',
            'Accept': 'application/vnd.github.v3+json'
        })
    
    def get_pr_files(self, owner, repo, pr_number):
        """
        Obtém arquivos e diffs de uma Pull Request.
        
        Recupera a lista de arquivos modificados em uma PR com seus respectivos
        diffs no formato unificado. Ideal para análise de código automatizada.
        
        Args:
            owner: Dono do repositório (user/org)
            repo: Nome do repositório  
            pr_number: Número da PR
            
        Returns:
            List[(filename, patch)]: Lista de tuplas com nome do arquivo e 
            diff das alterações. Patch é None para arquivos binários.
            
        Raises:
            HTTPError: Para erros 4xx/5xx da API
            RequestException: Para erros de rede
            
        Example:
            >>> files = get_pr_files("torvalds", "linux", 1234)
            >>> for name, diff in files:
            >>>     print(f"Modificações em {name}:")
            >>>     print(diff or "Arquivo binário")
        """
        url = f"https://api.github.com/repos/{owner}/{repo}/pulls/{pr_number}/files"
        
        response = self.session.get(url)
        response.raise_for_status()
        
        files = response.json()
        return [(file['filename'], file['patch']) for file in files]
    
    def post_pr_comment(self, owner, repo, pr_number, comment):
        url = f"https://api.github.com/repos/{owner}/{repo}/issues/{pr_number}/comments"
        
        data = {
            "body": comment
        }
        
        response = self.session.post(url, json=data)
        response.raise_for_status()
        return response.json()
