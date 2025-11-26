import subprocess
import os

def initialize_git_repo(project_root):
    try:
        # set a repo-local identity if global is missing
        subprocess.call(["git", "init"], cwd=project_root)
        # try commit - avoid failing the generator if user identity missing
        subprocess.call(["git", "add", "."], cwd=project_root)
        # set local user identity if not set (best effort)
        try:
            subprocess.check_call(["git", "config", "user.email"], cwd=project_root, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        except subprocess.CalledProcessError:
            subprocess.call(["git", "config", "user.email", "you@example.com"], cwd=project_root)
            subprocess.call(["git", "config", "user.name", "AutoGenerator"], cwd=project_root)

        subprocess.call(["git", "commit", "-m", "Initial commit (generated)"], cwd=project_root)
        print("Initialized local git repository.")
    except Exception as ex:
        print("Git initialization failed:", ex)
