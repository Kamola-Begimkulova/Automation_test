from pages.base_page import BasePage

class HomePage(BasePage):
    def navigate_to_home(self):
        self.navigate("https://www.automationexercise.com")

    def click_signup_login_button(self):
        self.page.click("a[href='/login']")

    def add_two_products_to_cart(self):
        # 1-mahsulotni qo'shish
        self.page.locator("a[data-product-id='1']").first.click()
        self.page.click("button.btn-success:has-text('Continue Shopping')")
        
        # 2-mahsulotni qo'shish
        self.page.locator("a[data-product-id='2']").first.click()
        self.page.click("u:has-text('View Cart')") # Savatchaga o'tish