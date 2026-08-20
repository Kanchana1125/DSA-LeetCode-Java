from playwright.sync_api import sync_playwright
import re
from pathlib import Path
import subprocess
import time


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

    words = problem_name.split()

    filename = "".join(
        word.capitalize()
        for word in words
    )

    return filename + ".java"


# ============================================================
# FIND LATEST SUBMISSION
# ============================================================

def find_latest_submission(page):

    print("\nSearching for Recent AC submissions...")

    selector = 'a[href*="/submissions/detail/"]'

    # LeetCode loads Recent AC dynamically.
    # Try multiple times.

    for attempt in range(1, 6):

        print(
            f"Attempt {attempt}/5..."
        )

        try:

            page.wait_for_selector(
                selector,
                state="visible",
                timeout=5000
            )

            links = page.locator(
                selector
            )

            count = links.count()

            if count > 0:

                print(
                    f"Found {count} recent submission links."
                )

                return links.nth(0)

        except Exception:

            print(
                "Recent AC links not ready yet."
            )

        time.sleep(2)

    return None


# ============================================================
# GET SUBMISSION PAGE TEXT
# ============================================================

def get_submission_text(page):

    print(
        "\nWaiting for submission code to load..."
    )

    for attempt in range(1, 6):

        print(
            f"Code loading attempt {attempt}/5..."
        )

        try:

            text = page.locator(
                "body"
            ).inner_text()

            # Check whether Java content exists
            if "Java" in text:

                print(
                    "✅ Java content detected on page."
                )

                return text

        except Exception:

            print(
                "Waiting for page text..."
            )

        time.sleep(2)

    return None


# ============================================================
# EXTRACT JAVA CODE
# ============================================================

def extract_java_code(text):

    if not text:
        return None

    # LeetCode can have slightly different text layouts.
    markers = [
        "Code\nJava\n",
        "Code\nJava",
        "Java\n"
    ]

    code = None

    for marker in markers:

        if marker in text:

            print(
                f"✅ Found code marker: {repr(marker)}"
            )

            code = text.split(
                marker,
                1
            )[1]

            break

    if code is None:

        return None

    # --------------------------------------------------------
    # Stop at "View more"
    # --------------------------------------------------------

    if "View more" in code:

        code = code.split(
            "View more",
            1
        )[0]

    # --------------------------------------------------------
    # Find beginning of actual Java code
    # --------------------------------------------------------

    possible_starts = [
        "import ",
        "class Solution",
        "public class",
        "class Main"
    ]

    start_position = None

    for start in possible_starts:

        position = code.find(start)

        if position != -1:

            if (
                start_position is None
                or position < start_position
            ):

                start_position = position

    if start_position is not None:

        code = code[start_position:]

    # --------------------------------------------------------
    # Remove line numbers
    # --------------------------------------------------------

    lines = code.splitlines()

    cleaned_lines = []

    for line in lines:

        line = re.sub(
            r"^\s*\d+\s?",
            "",
            line
        )

        cleaned_lines.append(line)

    code = "\n".join(
        cleaned_lines
    ).strip()

    if not code:

        return None

    return code


# ============================================================
# MAIN EXTRACTION
# ============================================================

def extract_solution():

    with sync_playwright() as p:

        print(
            "Connecting to automation Chrome..."
        )

        # Connect to the Chrome instance
        # running with remote debugging enabled.

        browser = p.chromium.connect_over_cdp(
            "http://127.0.0.1:9222"
        )

        context = browser.contexts[0]

        # ----------------------------------------------------
        # OPEN LEETCODE PROFILE
        # ----------------------------------------------------

        page = context.new_page()

        print(
            "Opening LeetCode profile..."
        )

        # ----------------------------------------------------
        # IMPORTANT:
        # LeetCode sometimes takes a long time to finish
        # navigation even though the page is already usable.
        #
        # Therefore:
        # - Allow up to 60 seconds
        # - If navigation times out, continue anyway
        # ----------------------------------------------------

        try:

            page.goto(
                "https://leetcode.com/u/Kanchana25/",
                wait_until="domcontentloaded",
                timeout=60000
            )

        except Exception:

            print(
                "⚠️ Profile navigation timed out."
            )

            print(
                "Continuing because Chrome may already "
                "have loaded the page..."
            )

        # Give LeetCode JavaScript time to render
        page.wait_for_timeout(
            3000
        )

        print(
            "Profile loaded."
        )

        # ----------------------------------------------------
        # FIND LATEST RECENT AC
        # ----------------------------------------------------

        latest_submission = find_latest_submission(
            page
        )

        if latest_submission is None:

            print(
                "\n❌ No recent submission links found."
            )

            page.close()
            browser.close()

            return

        # ----------------------------------------------------
        # GET PROBLEM NAME
        # ----------------------------------------------------

        problem_text = (
            latest_submission
            .inner_text()
            .strip()
        )

        lines = problem_text.splitlines()

        problem_name = lines[0].strip()

        # ----------------------------------------------------
        # GET SUBMISSION URL
        # ----------------------------------------------------

        submission_url = (
            latest_submission
            .get_attribute("href")
        )

        if not submission_url:

            print(
                "❌ Could not get submission URL."
            )

            page.close()
            browser.close()

            return

        # ----------------------------------------------------
        # GET SUBMISSION ID
        # ----------------------------------------------------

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

        try:

            submission_page.goto(
                full_submission_url,
                wait_until="domcontentloaded",
                timeout=60000
            )

        except Exception:

            print(
                "⚠️ Submission page navigation timed out."
            )

            print(
                "Continuing because the page may "
                "already be loaded..."
            )

        # Give LeetCode time to render the code
        submission_page.wait_for_timeout(
            5000
        )

        print(
            "✅ Submission page opened."
        )

        # ----------------------------------------------------
        # GET PAGE TEXT
        # ----------------------------------------------------

        text = get_submission_text(
            submission_page
        )

        if text is None:

            print(
                "\n❌ Java content did not load."
            )

            print(
                "The submission page may need more time."
            )

            submission_page.close()
            page.close()
            browser.close()

            return

        # ----------------------------------------------------
        # EXTRACT JAVA
        # ----------------------------------------------------

        code = extract_java_code(
            text
        )

        if code is None:

            print(
                "\n❌ Java code section not found."
            )

            # Debug information
            print(
                "\n========== DEBUG: PAGE TEXT =========="
            )

            print(
                text[:5000]
            )

            print(
                "========== END DEBUG =========="
            )

            submission_page.close()
            page.close()
            browser.close()

            return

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
        # CREATE JAVA FILE NAME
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
        #
        # IMPORTANT:
        # This happens ONLY after Java extraction
        # succeeds.
        # ----------------------------------------------------

        save_last_submission(
            submission_id
        )

        print(
            f"\n✅ Submission {submission_id} "
            "marked as synced."
        )

        # ----------------------------------------------------
        # CLOSE PAGES
        # ----------------------------------------------------

        submission_page.close()

        page.close()

        browser.close()

        # ----------------------------------------------------
        # GITHUB SYNC
        # ----------------------------------------------------

        push_to_github()


# ============================================================
# PROGRAM START
# ============================================================

if __name__ == "__main__":

    extract_solution()