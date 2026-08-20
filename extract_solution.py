from playwright.sync_api import sync_playwright
import re
from pathlib import Path
import subprocess


def push_to_github():
    print("\n========== GITHUB SYNC ==========")

    print("📦 Adding files...")

    subprocess.run(
        ["git", "add", "."],
        check=True
    )

    print("📝 Creating commit...")

    commit = subprocess.run(
        ["git", "commit", "-m", "Add LeetCode solution"],
        capture_output=True,
        text=True
    )

    if commit.stdout:
        print(commit.stdout)

    if commit.stderr:
        print(commit.stderr)

    if commit.returncode != 0:

        if "nothing to commit" in commit.stdout:
            print("ℹ️ No new changes to commit.")
            return

        print("❌ Git commit failed.")
        return

    print("🚀 Pushing to GitHub...")

    push = subprocess.run(
        ["git", "push", "origin", "main"],
        capture_output=True,
        text=True
    )

    if push.stdout:
        print(push.stdout)

    if push.stderr:
        print(push.stderr)

    if push.returncode == 0:
        print("✅ Successfully pushed to GitHub!")

    else:
        print("❌ GitHub push failed.")


def make_filename(problem_name):

    # Remove special characters
    problem_name = re.sub(
        r"[^a-zA-Z0-9\s]",
        "",
        problem_name
    )

    # Convert words into PascalCase
    words = problem_name.split()

    filename = "".join(
        word.capitalize()
        for word in words
    )

    return filename + ".java"


def extract_solution():

    with sync_playwright() as p:

        print("Connecting to automation Chrome...")

        browser = p.chromium.connect_over_cdp(
            "http://127.0.0.1:9222"
        )

        context = browser.contexts[0]

        # Create a new page
        page = context.new_page()

        print("Opening LeetCode profile...")

        page.goto(
            "https://leetcode.com/u/Kanchana25/",
            wait_until="domcontentloaded"
        )

        page.wait_for_timeout(3000)

        print("Profile loaded.")

        # Find Recent AC submission links
        submission_links = page.locator(
            'a[href*="/submissions/detail/"]'
        )

        count = submission_links.count()

        print(f"Found {count} recent submission links.")

        if count == 0:

            print("❌ No submission links found.")

            page.close()
            browser.close()

            return

        # First submission should be the latest Recent AC
        latest_submission = submission_links.nth(0)

        problem_name = latest_submission.inner_text().splitlines()[0].strip()
        submission_url = latest_submission.get_attribute("href")

        print("\n========== LATEST SUBMISSION ==========")

        print("Problem:", problem_name)

        print(
            "URL:",
            "https://leetcode.com" + submission_url
        )

        # Open submission
        submission_page = context.new_page()

        submission_page.goto(
            "https://leetcode.com" + submission_url,
            wait_until="domcontentloaded"
        )

        submission_page.wait_for_timeout(3000)

        print("\n✅ Submission page opened.")

        # Get visible text
        text = submission_page.locator(
            "body"
        ).inner_text()

        # Check Java
        marker = "Code\nJava\n"

        if marker not in text:

            print("❌ Java code section not found.")

            submission_page.close()
            page.close()
            browser.close()

            return

        # Extract code
        code = text.split(
            marker,
            1
        )[1]

        # Stop at View more
        if "View more" in code:

            code = code.split(
                "View more",
                1
            )[0]

        # Remove line numbers
        lines = code.splitlines()

        cleaned_lines = []

        for line in lines:

            line = re.sub(
                r"^\d+",
                "",
                line
            )

            cleaned_lines.append(line)

        code = "\n".join(
            cleaned_lines
        ).strip()

        # Create solutions directory
        solution_dir = Path("solutions")

        solution_dir.mkdir(
            exist_ok=True
        )

        # Automatically create filename
        filename = make_filename(
            problem_name
        )

        output_file = (
            solution_dir / filename
        )

        # Save solution
        output_file.write_text(
            code,
            encoding="utf-8"
        )

        print("\n✅ Java solution extracted!")

        print("Problem:", problem_name)

        print("Saved to:")

        print(output_file)

        print("\n========== CODE ==========")

        print(code)

        print("========== END CODE ==========")

        submission_page.close()
        page.close()
        browser.close()

        # Push to GitHub
        push_to_github()


if __name__ == "__main__":

    extract_solution()