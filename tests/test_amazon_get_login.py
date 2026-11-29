from pages.pages_amazon_it import AmazonIt


class _AccountLabel:
    def __init__(self, text):
        self.text = text

    def is_displayed(self):
        return True


class _Driver:
    def __init__(self, text):
        self.text = text
        self.lookups = []

    def find_element(self, by, value):
        self.lookups.append((by, value))
        return _AccountLabel(self.text)


def test_get_login_returns_visible_account_label():
    driver = _Driver("Ciao Kristina")
    page = AmazonIt(driver, "https://www.amazon.it")

    assert page.get_login() == "Ciao Kristina"
    assert driver.lookups == [("id", "nav-link-accountList-nav-line-1")]


def test_is_logged_in_uses_account_label():
    page = AmazonIt(_Driver("Ciao Kristina"), "https://www.amazon.it")

    assert page.is_logged_in("Kristina") is True
    assert page.is_logged_in("Mario") is False
