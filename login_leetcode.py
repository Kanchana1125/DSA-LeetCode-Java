from playwright.sync_api import sync_playwright

with sync_playwright() as p:

    print("Connecting to automation Chrome...")

    browser = p.chromium.connect_over_cdp(
        "http://127.0.0.1:9222"
    )

    print("✅ Connected to Chrome")

    context = browser.contexts[0]

    # Find the Height Checker submission page
    page = None

    for pge in context.pages:
        if "/submissions/detail/" in pge.url:
            page = pge
            break

    if page is None:
        print("❌ Submission page not found.")
    else:
        print("✅ Submission page found")
        print("URL:", page.url)
        print("Title:", page.title())

        # Give LeetCode time to render the submission
        page.wait_for_timeout(3000)

        text = page.locator("body").inner_text()

        print("\n========== SUBMISSION PAGE ==========")
        print(text[:5000])
        print("========== END ==========")

    input("\nPress ENTER to disconnect...")

    browser.close()