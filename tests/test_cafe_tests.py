from playwright.sync_api import Page, expect, Position

def test_playwright_basic_test_3(page: Page):
    page.goto("https://devexpress.github.io/testcafe/example/")
    name_input = "Vlad Waiz"


    page.get_by_test_id("name-input").type(name_input, delay=200)

    page.get_by_test_id("remote-testing-checkbox").click()

    page.get_by_test_id("reusing-js-code-checkbox").click()

    page.get_by_test_id("parallel-testing-checkbox").click()

    page.get_by_test_id("ci-checkbox").click()

    page.get_by_test_id("analysis-checkbox").click()

    page.get_by_test_id("macos-radio").click(delay=2)

    page.get_by_test_id("preferred-interface-select").select_option("Both")

    page.get_by_test_id("tried-testcafe-checkbox").click(delay=200)

    handle = page.locator(".ui-slider-handle")
    slider = page.locator(".ui-slider")

    handle.drag_to(
        slider,
        target_position = Position (x= 150, y = 0)
    )

    page.get_by_test_id("comments-area").type("Thinking increases sorrow", delay=200)

    page.get_by_test_id("submit-button").click(delay=200)

    expect(page).to_have_url("https://devexpress.github.io/testcafe/example/thank-you.html")
    expect(page.locator("h1")).to_have_text(f"Thank you, {name_input}!")
    expect(page.locator("body")).to_contain_text("To learn more about TestCafe, please visit")
    expect(page).to_have_title("Thank you!")