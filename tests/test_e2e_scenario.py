import time
from pages.home_page import HomePage
from pages.login_signup_page import LoginSignupPage
from pages.cart_page import CartPage

def test_full_e2e_workflow(page):
    home_page = HomePage(page)
    login_page = LoginSignupPage(page)
    cart_page = CartPage(page)
    
    # Random email yaratish (har safar yangi foydalanuvchi bo'lishi uchun)
    test_email = f"testuser_{int(time.time())}@btectest.com"

    # 1. Bosh sahifaga kirish va Ro'yxatdan o'tishga o'tish
    home_page.navigate_to_home()
    home_page.click_signup_login_button()
    
    # 2. Ro'yxatdan o'tish (Registration)
    login_page.fill_initial_signup("BTEC Student", test_email)
    login_page.fill_registration_details(
        password="SecurePassword123!",
        first_name="BTEC",
        last_name="Student",
        address="123 Test Street",
        state="Tashkent",
        city="Tashkent",
        zipcode="100000",
        mobile="+998901234567"
    )
    
    # 3. 2 ta mahsulotni savatchaga qo'shish
    home_page.navigate_to_home() # Bosh sahifaga qaytish
    home_page.add_two_products_to_cart()
    
    # 4. Savatchani tekshirish (Check added products)
    cart_page.verify_products_in_cart()
    
    # 5. To'lovga o'tish (Buy all products)
    cart_page.proceed_to_checkout()
    
    # Tekshirish uchun ozgina kutish (vizual ko'rish uchun)
    page.wait_for_timeout(3000)