import tempfile
import os
from git import Repo


def clone_repository(repo_url: str):

    temp_dir = tempfile.mkdtemp()

    Repo.clone_from(repo_url, temp_dir, depth=1)

    code_files = []

    for root, dirs, files in os.walk(temp_dir):

        for file in files:

            if file.endswith((".py", ".js", ".java", ".cpp")):

                file_path = os.path.join(root, file)

                try:
                    with open(file_path, "r", encoding="utf-8") as f:
                        code_files.append(f.read())
                except:
                    pass

    return code_files