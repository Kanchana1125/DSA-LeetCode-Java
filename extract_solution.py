from playwright.sync_api import sync_playwright
import re
from pathlib import Path


def extract_solution():
    with sync_playwright() as p:

        print("Connecting to automation Chrome...")

        browser = p.chromium.connect_over_cdp(
            "http://127.0.0.1:9222"
        )

        context = browser.contexts[0]

        submission_page = None

        for page in context.pages:
            if "/submissions/detail/" in page.url:
                submission_page = page
                break

        if submission_page is None:
            print("❌ Submission page not found.")
            browser.close()
            return

        print("✅ Submission page found")
        print("URL:", submission_page.url)

        submission_page.wait_for_timeout(2000)

        # Get all visible text from the submission page
        text = submission_page.locator("body").inner_text()

        # Find the Java code section
        marker = "Code\nJava\n"

        if marker not in text:
            print("❌ Java code section not found.")
            browser.close()
            return

        code = text.split(marker, 1)[1]

        # Stop before "View more"
        if "View more" in code:
            code = code.split("View more", 1)[0]

        # Remove line numbers from the beginning of lines
        lines = code.splitlines()

        cleaned_lines = []

        for line in lines:
            line = re.sub(r"^\d+", "", line)
            cleaned_lines.append(line)

        code = "\n".join(cleaned_lines).strip()

        # Create solutions directory if it doesn't exist
        solution_dir = Path("solutions")
        solution_dir.mkdir(exist_ok=True)

        # Save the Java solution
        output_file = solution_dir / "HeightChecker.java"

        output_file.write_text(
            code,
            encoding="utf-8"
        )

        print("\n✅ Java solution extracted!")
        print("Saved to:")
        print(output_file)

        print("\n========== CODE ==========")
        print(code)
        print("========== END CODE ==========")

        browser.close()


if __name__ == "__main__":
    extract_solution()