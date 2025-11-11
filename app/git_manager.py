import os
import git
import shutil
from .utils import generate_random_string

def clone_repo(git_url: str, repo_directory: str):
    if os.path.exists(repo_directory):
        shutil.rmtree(repo_directory)
    os.makedirs(repo_directory, exist_ok=True)
    git.Repo.clone_from(git_url, repo_directory)
    return repo_directory