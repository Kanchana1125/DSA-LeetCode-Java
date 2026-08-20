from playwright.sync_api import sync_playwright
import re
from pathlib import Path
import subprocess


# ============================================================
# GITHUB SYNC
# ============================================================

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

    # Check whether commit was successful
    if commit.returncode != 0:

        if "nothing to commit" in commit.stdout:
            print("ℹ️ No new changes to commit.")
            return

        print("❌ Git commit failed.")
        return

    # Push to GitHub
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


# ============================================================
# SUBMISSION TRACKING
# ============================================================

def get_last_submission():

    file = Path("last_submission.txt")

    if not file.exists():
        return None

    return file.read_text(
        encoding="utf-8"
    ).strip()


def save_last_submission(submission_id):

    Path("last_submission.txt").write_text(
        submission_id,
        encoding="utf-8"
    )


# ============================================================
# CREATE JAVA FILENAME
# ============================================================

def make_filename(problem_name):

    # Remove special characters
    problem_name = re.sub(
        r"[^a-zA-Z0-9\s]",
        "",
        problem_name
    )

    # Split into words
    words = problem_name.split()

    # Convert to PascalCase
    filename = "".join(
        word.capitalize()
        for word in words
    )

    return filename + ".java"


# ============================================================
# MAIN EXTRACTION
# ============================================================

def extract_solution():

    with sync_playwright() as p:

        print("Connecting to automation Chrome...")

        browser = p.chromium.connect_over_cdp(
            "http://127.0.0.1:9222"
        )

        context = browser.contexts[0]

        # ----------------------------------------------------
        # OPEN LEETCODE PROFILE
        # ----------------------------------------------------

        page = context.new_page()

        print("Opening LeetCode profile...")

        page.goto(
            "https://leetcode.com/u/Kanchana25/",
            wait_until="domcontentloaded"
        )

        page.wait_for_timeout(3000)

        print("Profile loaded.")

        # ----------------------------------------------------
        # FIND RECENT ACCEPTED SUBMISSIONS
        # ----------------------------------------------------

        submission_links = page.locator(
            'a[href*="/submissions/detail/"]'
        )

        count = submission_links.count()

        print(
            f"Found {count} recent submission links."
        )

        if count == 0:

            print("❌ No submission links found.")

            page.close()
            browser.close()

            return

        # ----------------------------------------------------
        # GET LATEST SUBMISSION
        # ----------------------------------------------------

        latest_submission = submission_links.nth(0)

        # LeetCode gives text like:
        #
        # Height Checker
        # 2 days ago
        #
        # We only want the first line.

        problem_name = (
            latest_submission
            .inner_text()
            .splitlines()[0]
            .strip()
        )

        submission_url = (
            latest_submission
            .get_attribute("href")
        )

        # Extract submission ID
        submission_id = (
            submission_url
            .rstrip("/")
            .split("/")[-1]
        )

        full_submission_url = (
            "https://leetcode.com"
            + submission_url
        )

        print(
            "\n========== LATEST SUBMISSION =========="
        )

        print(
            "Problem:",
            problem_name
        )

        print(
            "Submission ID:",
            submission_id
        )

        print(
            "URL:",
            full_submission_url
        )

        # ----------------------------------------------------
        # DUPLICATE CHECK
        # ----------------------------------------------------

        last_submission = get_last_submission()

        if last_submission == submission_id:

            print(
                "\nℹ️ This submission is already synced."
            )

            print(
                "Submission ID:",
                submission_id
            )

            print(
                "Nothing to do."
            )

            page.close()
            browser.close()

            return

        print(
            "\n🆕 New submission detected!"
        )

        # ----------------------------------------------------
        # OPEN SUBMISSION PAGE
        # ----------------------------------------------------

        submission_page = context.new_page()

        print(
            "\nOpening submission page..."
        )

        submission_page.goto(
            full_submission_url,
            wait_until="domcontentloaded"
        )

        submission_page.wait_for_timeout(3000)

        print(
            "✅ Submission page opened."
        )

        # ----------------------------------------------------
        # GET PAGE TEXT
        # ----------------------------------------------------

        text = submission_page.locator(
            "body"
        ).inner_text()

        # ----------------------------------------------------
        # CHECK FOR JAVA
        # ----------------------------------------------------

        marker = "Code\nJava\n"

        if marker not in text:

            print(
                "❌ Java code section not found."
            )

            submission_page.close()
            page.close()
            browser.close()

            return

        # ----------------------------------------------------
        # EXTRACT JAVA CODE
        # ----------------------------------------------------

        code = text.split(
            marker,
            1
        )[1]

        # Stop before "View more"
        if "View more" in code:

            code = code.split(
                "View more",
                1
            )[0]

        # ----------------------------------------------------
        # REMOVE LINE NUMBERS
        # ----------------------------------------------------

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

        # ----------------------------------------------------
        # CREATE SOLUTIONS DIRECTORY
        # ----------------------------------------------------

        solution_dir = Path(
            "solutions"
        )

        solution_dir.mkdir(
            exist_ok=True
        )

        # ----------------------------------------------------
        # CREATE AUTOMATIC JAVA FILENAME
        # ----------------------------------------------------

        filename = make_filename(
            problem_name
        )

        output_file = (
            solution_dir / filename
        )

        # ----------------------------------------------------
        # SAVE JAVA SOLUTION
        # ----------------------------------------------------

        output_file.write_text(
            code,
            encoding="utf-8"
        )

        print(
            "\n✅ Java solution extracted!"
        )

        print(
            "Problem:",
            problem_name
        )

        print(
            "Saved to:"
        )

        print(
            output_file
        )

        # ----------------------------------------------------
        # DISPLAY CODE
        # ----------------------------------------------------

        print(
            "\n========== CODE =========="
        )

        print(code)

        print(
            "========== END CODE =========="
        )

        # ----------------------------------------------------
        # MARK SUBMISSION AS SYNCED
        # ----------------------------------------------------

        save_last_submission(
            submission_id
        )

        print(
            f"\n✅ Submission {submission_id} "
            "marked as synced."
        )

        # ----------------------------------------------------
        # CLOSE BROWSER CONNECTION
        # ----------------------------------------------------

        submission_page.close()
        page.close()
        browser.close()

        # ----------------------------------------------------
        # PUSH TO GITHUB
        # ----------------------------------------------------

        push_to_github()


# ============================================================
# PROGRAM START
# ============================================================

if __name__ == "__main__":

    extract_solution()