from pages.base_page import BasePage

class CartPage(BasePage):
    def verify_products_in_cart(self):
        # Savatchada mahsulotlar borligini tekshirish
        product_1 = self.page.locator("tr#product-1")
        product_2 = self.page.locator("tr#product-2")
        
        assert product_1.is_visible(), "1-mahsulot savatchada yo'q!"
        assert product_2.is_visible(), "2-mahsulot savatchada yo'q!"

    def proceed_to_checkout(self):
        # To'lovga o'tish
        self.page.click("a.check_out")