from playwright.sync_api import Page, expect

from pages.base_page import BasePage


class RegistrationPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)

        # Локаторы элементов страницы
        self.email_registration_input = page.get_by_test_id('registration-form-email-input').locator('input')
        self.user_registration_input = page.get_by_test_id('registration-form-username-input').locator('input')
        self.password_registration_input = page.get_by_test_id('registration-form-password-input').locator('input')
        self.button_registration = page.get_by_test_id('registration-page-registration-button')
        self.login_link = page.get_by_test_id('registration-page-login-link')

    def fill_registration_form(self, email: str, user: str, password: str):
        self.email_registration_input.fill(email)
        expect(self.email_registration_input).to_have_value(email)

        self.user_registration_input.fill(user)
        expect(self.user_registration_input).to_have_value(user)

        self.password_registration_input.fill(password)
        expect(self.password_registration_input).to_have_value(password)

    def click_registration_button(self):
        self.button_registration.click()

    def click_login_link(self):
        self.login_link.click()

