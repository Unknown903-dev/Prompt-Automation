import os

# this command opens the application directly on terminal
def open_app(name = "VS"):
    if name == "VS":
        os.system("open -a \"Visual Studio Code\"")
    elif name == "GPT":
        os.system("open -a \"Chatgpt\"")
    elif name == "Claude":
        os.system("open -a \"Claude\"")


# Replace with the actual path to your application
def stage_files(your_project_file_path):
    os.system(
        f" cd {your_project_file_path} &&"
         " git add --all")


# creates a patch file of the changes made to the codebase and saves it to desktop
def git_diff(your_project_file_path):
    try:
        exit_code = os.system(
            f"cd {your_project_file_path} &&"
            "git diff HEAD > ~/Desktop/0-task-instance-review.patch"
        )
        if exit_code != 0:
            raise RuntimeError(f"Command failed with exit code {exit_code}")
    except Exception as e:
        print(f"head to commands.py file and check the git_diff() change the file path to your repo")

def copy_hook(ai):
    if ai == 1:
        os.system("cp codex/hooks.json ~/.codex/hooks.json")
    elif ai == 2:
        os.system("cp claude/settings.json ~/.claude/settings.json")
    else:
        print("type 1 or 2")
        exit()
        
def remove_hook(ai):
    if ai == 1:
        os.system("rm ~/.codex/hooks.json")
    elif ai == 2:
        os.system("rm ~/.claude/settings.json")
    else:
        print("type 1 or 2")
        exit()
