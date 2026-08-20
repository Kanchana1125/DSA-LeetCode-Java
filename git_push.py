import subprocess


def run_git_command(command):
    result = subprocess.run(
        command,
        capture_output=True,
        text=True
    )

    print(result.stdout)

    if result.stderr:
        print(result.stderr)

    if result.returncode != 0:
        raise Exception(f"Git command failed: {' '.join(command)}")


def push_to_github():
    print("========== GITHUB SYNC ==========")

    # Add all changed files
    print("\n📦 Adding files...")
    run_git_command(["git", "add", "."])

    # Create commit
    print("\n📝 Creating commit...")
    run_git_command([
        "git",
        "commit",
        "-m",
        "Add LeetCode solution"
    ])

    # Push to GitHub
    print("\n🚀 Pushing to GitHub...")
    run_git_command([
        "git",
        "push",
        "origin",
        "main"
    ])

    print("\n✅ Successfully pushed to GitHub!")


if __name__ == "__main__":
    push_to_github()