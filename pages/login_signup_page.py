from pages.base_page import BasePage

class LoginSignupPage(BasePage):
    def fill_initial_signup(self, name, email):
        # Ism va email kiritib, Signup tugmasini bosish
        self.page.fill("input[data-qa='signup-name']", name)
        self.page.fill("input[data-qa='signup-email']", email)
        self.page.click("button[data-qa='signup-button']")

    def fill_registration_details(self, password, first_name, last_name, address, state, city, zipcode, mobile):
        # To'liq formani to'ldirish
        self.page.check("#id_gender1") # Erkak (Mr.) ni tanlash
        self.page.fill("input[data-qa='password']", password)
        self.page.fill("input[data-qa='first_name']", first_name)
        self.page.fill("input[data-qa='last_name']", last_name)
        self.page.fill("input[data-qa='address']", address)
        self.page.select_option("select[data-qa='country']", "United States")
        self.page.fill("input[data-qa='state']", state)
        self.page.fill("input[data-qa='city']", city)
        self.page.fill("input[data-qa='zipcode']", zipcode)
        self.page.fill("input[data-qa='mobile_number']", mobile)
        
        # Account yaratish tugmasini bosish
        self.page.click("button[data-qa='create-account']")
        self.page.click("a[data-qa='continue-button']") # Davom etish