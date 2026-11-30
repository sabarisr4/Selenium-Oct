from utils. login_page import login_locators


class LoginPage:
    def __init__(self, driver):
        self.driver = driver

    def enter_username(self, username):
            self.driver.find_element_by_xpath('//*[@id="username"]').send_keys(username)

    def enter_password(self, password):
           self.driver.find_element_by_xpath('//*[@id="password"]').send_keys(password)

    def click_login(self):
        self.driver.find_element_by_xpath('//*[@id="login"]').click()


    def login(self,):
        self.enter_username(username=)
        self.enter_password(password=)
        self.click_login()


