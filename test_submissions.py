from playwright.sync_api import sync_playwright

with sync_playwright() as p:

    print("Connecting to Chrome...")

    browser = p.chromium.connect_over_cdp(
        "http://127.0.0.1:9222"
    )

    context = browser.contexts[0]

    page = context.new_page()

    print("Opening LeetCode profile...")

    page.goto("https://leetcode.com/u/Kanchana25/")

    page.wait_for_timeout(5000)

    print("URL:", page.url)

    print("\n========== PROFILE PAGE TEXT ==========\n")

    print(page.locator("body").inner_text())

    print("\n========== LINKS ==========\n")

    for link in page.locator("a").all():

        try:
            text = link.inner_text().strip()
            href = link.get_attribute("href")

            if text or href:
                print(f"TEXT: {text} | HREF: {href}")

        except:
            pass

    print("\n========== END ==========")

    page.close()
    browser.close()