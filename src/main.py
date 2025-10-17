from modules.GitHubClient import (
    GitHubClient,
)

from modules.Config import Config

import sys

sys.stdout.reconfigure(encoding='utf-8')


conf = Config()

GITHUB_TOKEN = conf.get_env_var()['gh_token']
GITHUB_OWNER = conf.get_env_var()['gh_owner']
GITHUB_REPO = conf.get_env_var()['gh_repo']
GITHUB_PR = conf.get_env_var()['gh_pr']

ghClient = GitHubClient(GITHUB_TOKEN)

files = ghClient.get_pr_files(GITHUB_OWNER, GITHUB_REPO, GITHUB_PR)
files = ghClient.post_pr_comment(GITHUB_OWNER, GITHUB_REPO, GITHUB_PR, 'test comment!')