# GitHub Quality AI

Este repositório contém um script Python que interage com a API do GitHub.

Passos básicos para começar:

1. Copie o arquivo `.env.example` (ou crie um arquivo chamado `.env`) na raiz do projeto e adicione as variáveis de ambiente necessárias.

2. Variáveis de ambiente esperadas (definidas em `src/modules/Config.py`):

- `GITHUB_TOKEN` (obrigatório) — Token pessoal do GitHub com permissões para ler/ comentar PRs.
- `GITHUB_OWNER` — Dono/organização do repositório alvo.
- `GITHUB_REPO` — Nome do repositório alvo.
- `GITHUB_PR` — Número do pull request a ser analisado.

Exemplo mínimo de `.env`:

```
GITHUB_TOKEN=ghp_xxx_your_token_here
GITHUB_OWNER=meu-usuario-ou-org
GITHUB_REPO=meu-repositorio
GITHUB_PR=1
```

3. Instale dependências:

```powershell
pip install -r requirements.txt
```

4. Execute o script:

```powershell
python src\main.py
```