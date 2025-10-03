from playwright.sync_api import Page, TimeoutError as PlaywrightTimeoutError

class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.username_input = "input#useremail"
        self.password_input = "input#password"
        self.login_button = "button.btn-login"
        self.pop_button =  "button#account-pop-button"
        self.sign_out_button = "text=Sign out"
        self.error_message = "div#toastContainer"

    def open(self, url):
        try:
            self.page.goto(url, timeout=10000)
        except PlaywrightTimeoutError:
            raise Exception("Page load timed out")

    def login(self, username, password):
        try:
            self.page.fill(self.username_input, username)
            self.page.fill(self.password_input, password)
            self.page.click(self.login_button)
        except PlaywrightTimeoutError:
            raise Exception("Login elements not found")

    def validate_input_boxes(self):
        assert self.page.is_visible(self.username_input)
        assert self.page.is_visible(self.password_input)

    def validate_login_button(self):
        assert self.page.is_enabled(self.login_button)

    def click_pop_button(self):
        return self.page.click(self.pop_button)

    def logout(self):
        try:
            self.page.click(self.sign_out_button)
        except PlaywrightTimeoutError:
            raise Exception("Logout button not found")

    def get_error_login(self):
        return self.error_message
