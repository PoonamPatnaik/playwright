import time

from playwright.async_api import Playwright
from playwright.sync_api import Page, expect


def test_playwrightBasic(playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")

def test_playwrightShortcut(page:Page):
    page.goto("https://rahulshettyacademy.com/accounts/login/")

def test_successLogin(page:Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_label("username").fill("rahulshettyacademy")
    page.get_by_label("password").fill("Learning@830$3mK2")
    page.get_by_role("combobox").select_option("Consultant")
    page.locator("#terms").check()
    page.get_by_role("button",name ="Sign In").click()
    time.sleep(3)

def test_FailLogin(page:Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_label("username").fill("rahulshettyacademy")
    page.get_by_label("password").fill("L6666")
    page.get_by_role("combobox").select_option("Consultant")
    page.locator("#terms").check()
    page.get_by_role("button",name ="Sign In").click()
    expect(page.get_by_text("Incorrect username/password.")).to_be_visible()
    time.sleep(3)
def test_run_firefox(playwright:Playwright):
    fireflox_browser = playwright.firefox.launch(headless=False)
    # context = fireflox_browser.new_context()
    page = fireflox_browser.new_page()
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")



