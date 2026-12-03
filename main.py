import asyncio
import nest_asyncio
from playwright.async_api import async_playwright

nest_asyncio.apply()

async def fill_form(url: str) -> None:
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        page = await browser.new_page()
        await page.wait_for_timeout(2000)
        await page.goto(url)

        print("Filling the form...")


        # Fill text fields
        await page.get_by_label("First name").fill("Test")
        await page.wait_for_timeout(2000)
        await page.get_by_label("Surname").fill("West")
        await page.wait_for_timeout(2000)
        await page.get_by_label("Mobile number or email address").fill("+123456789")
        await page.wait_for_timeout(2000)
        await page.get_by_label("New password").fill("testwest")
        await page.wait_for_timeout(2000)

        # Select from dropdown
        await page.get_by_label("Year").select_option("2000")
        await page.wait_for_timeout(2000)
        # Check radio button
        await page.get_by_role("radio", name="Male", exact=True).check()
        await page.wait_for_timeout(2000)
        # Click Sign Up
        await page.get_by_role("button", name="Sign Up").click()
        await page.wait_for_timeout(2000)
        await page.wait_for_timeout(2000)
        print("Form filled successfully!")
        await browser.close()


url = "https://www.facebook.com/r.php?entry_point=login"
asyncio.run(fill_form(url))


# def main():
#     asyncio.run(fill_form(url))
#     nest_asyncio.apply()
#     assert ran == [True]
#     asyncio.run(this_is_curio())
