import os
from urllib.parse import urlsplit

from playwright.sync_api import expect, sync_playwright
from robot.api.deco import keyword, library


@library
class SauceDemo:
    @keyword("Abrir Sauce Demo")
    def open_sauce_demo(self, url: str, headless: bool = True):
        self.playwright = sync_playwright().start()
        self.browser = self.playwright.chromium.launch(
            headless=headless,
            executable_path=os.getenv("CHROMIUM_EXECUTABLE"),
        )
        context = self.browser.new_context(service_workers="block")
        allowed_origin = urlsplit(url).netloc

        def restrict_network(route):
            if urlsplit(route.request.url).netloc == allowed_origin:
                route.continue_()
            else:
                route.abort()

        context.route("**/*", restrict_network)
        self.page = context.new_page()
        self.page.goto(url, wait_until="domcontentloaded")

    @keyword("Fechar navegador")
    def close_browser(self):
        try:
            if getattr(self, "browser", None):
                self.browser.close()
        finally:
            if getattr(self, "playwright", None):
                self.playwright.stop()

    @keyword("Fazer login")
    def login(self, username, password):
        self.page.locator('[data-test="username"]').fill(username)
        self.page.locator('[data-test="password"]').fill(password)
        self.page.locator('[data-test="login-button"]').click()

    @keyword("Validar página de produtos")
    def verify_products_page(self, base_url):
        expect(self.page).to_have_url(f"{base_url.rstrip('/')}/inventory.html")
        title = self.page.locator('[data-test="title"]')
        expect(title).to_be_visible()
        expect(title).to_have_text("Products")
        expect(self.page.locator('[data-test="inventory-item"]').first).to_be_visible()

    @keyword("Validar erro de login")
    def verify_login_error(self, message):
        error = self.page.locator('[data-test="error"]')
        expect(error).to_be_visible()
        expect(error).to_have_text(message)

    @keyword("Adicionar produto ao carrinho")
    def add_product_to_cart(self, product_name):
        product = self.page.locator('[data-test="inventory-item"]').filter(
            has=self.page.get_by_text(product_name, exact=True)
        )
        product.get_by_role("button", name="Add to cart", exact=True).click()

    @keyword("Abrir carrinho")
    def open_cart(self):
        self.page.locator('[data-test="shopping-cart-link"]').click()

    @keyword("Validar produto no carrinho")
    def verify_product_in_cart(self, product_name):
        title = self.page.locator('[data-test="title"]')
        expect(title).to_be_visible()
        expect(title).to_have_text("Your Cart")
        product = self.page.locator('[data-test="cart-list"]').get_by_text(
            product_name, exact=True
        )
        expect(product).to_be_visible()

    @keyword("Fazer logout")
    def logout(self):
        self.page.get_by_role("button", name="Open Menu").click()
        self.page.locator('[data-test="logout-sidebar-link"]').click()

    @keyword("Validar tela de login")
    def verify_login_page(self, base_url):
        expect(self.page).to_have_url(f"{base_url.rstrip('/')}/")
        expect(self.page.locator('[data-test="username"]')).to_be_visible()
        expect(self.page.locator('[data-test="password"]')).to_be_visible()
        expect(self.page.locator('[data-test="login-button"]')).to_be_visible()
