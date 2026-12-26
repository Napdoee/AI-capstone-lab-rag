#!/usr/bin/env python3
"""Capture a screenshot of the running Streamlit chat UI for the report."""
import sys, time
from playwright.sync_api import sync_playwright

BIN = "/home/ubuntu/.cloakbrowser/chromium-159.0.8154.58.1-pro/chrome"
OUT = "report/figures/ui.png"

with sync_playwright() as p:
    browser = p.chromium.launch(executable_path="/home/ubuntu/.cache/ms-playwright/chromium_headless_shell-1148/chrome-linux/headless_shell", headless=True, args=["--no-sandbox"])
    page = browser.new_page(viewport={"width": 1280, "height": 900})
    page.goto("http://127.0.0.1:8501", wait_until="networkidle", timeout=60000)
    page.wait_for_selector("textarea", timeout=60000)
    time.sleep(3)
    page.fill("textarea", "Proyektor tidak menampilkan sinyal, apa yang harus dilakukan?")
    page.keyboard.press("Enter")
    page.wait_for_selector("text=Sumber", timeout=60000)
    time.sleep(2)
    try:
        page.click("text=Sumber", timeout=5000)
        time.sleep(1.5)
    except Exception:
        pass
    page.evaluate("window.scrollTo(0, 0)")
    time.sleep(1)
    page.screenshot(path=OUT, full_page=False)
    browser.close()
print("saved", OUT)
