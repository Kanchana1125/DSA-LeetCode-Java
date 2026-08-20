import subprocess


def run_git_command(command):
    result = subprocess.run(
        command,
        capture_output=True,
        text=True
    )

    if result.stdout:
        print(result.stdout)

    if result.stderr:
        print(result.stderr)

    return result


def push_to_github():
    print("========== GITHUB SYNC ==========")

    # 1. Add all changed files
    print("📦 Adding files...")
    run_git_command(["git", "add", "."])

    # 2. Create commit
    print("📝 Creating commit...")
    commit_result = run_git_command([
        "git",
        "commit",
        "-m",
        "Add LeetCode solution"
    ])

    # Check if there was actually something to commit
    if commit_result.returncode != 0:
        if "nothing to commit" in commit_result.stdout:
            print("ℹ️ No new changes to commit.")
            return

        print("❌ Commit failed.")
        return

    # 3. Push to GitHub
    print("🚀 Pushing to GitHub...")
    push_result = run_git_command([
        "git",
        "push",
        "origin",
        "main"
    ])

    if push_result.returncode == 0:
        print("✅ Successfully pushed to GitHub!")
    else:
        print("❌ GitHub push failed.")


if __name__ == "__main__":
    push_to_github()