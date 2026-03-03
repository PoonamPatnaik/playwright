from playwright.async_api import Page


def test_add_to_cart(page:Page):
    # Uesr Login
    # page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    # page.get_by_label("username").fill("rahulshettyacademy")
    # page.get_by_label("password").fill("Learning@830$3mK2")
    # page.get_by_role("combobox").select_option("Consultant")
    # page.locator("#terms").check()
    # page.get_by_role("button", name="Sign In").click()
    page.goto("https://rahulshettyacademy.com/angularpractice/shop")
    # Item Selection
    selected_item = page.locator("app-card").filter(has_text='iphone X')
    selected_item.get_by_role("button").click()
    selected_item = page.locator("app-card").filter(has_text='Nokia Edge')
    selected_item.get_by_role("button").click()