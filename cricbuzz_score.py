from playwright.sync_api import sync_playwright
from datetime import datetime

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://www.cricbuzz.com/")

    selector = "a[title='Live Cricket Score']"  # Replace with the actual selector for the score element
    page.wait_for_selector(selector)
    page.locator(selector).click()
    page.wait_for_load_state()
    livescoreselector = "a[class='w-full bg-cbWhite flex flex-col p-3 gap-1']"
    page.wait_for_selector(livescoreselector)
    score = page.locator(livescoreselector).first.inner_text()
    print(score)
    page.screenshot(path="score.png")   
    browser.close()
