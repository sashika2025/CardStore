from django.test import LiveServerTestCase
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

class CardListSeleniumTest(LiveServerTestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        chrome_options = Options()
        chrome_options.add_argument("--headless")
        cls.driver = webdriver.Chrome(options=chrome_options)
        cls.results = []  # list to track test results

    @classmethod
    def tearDownClass(cls):
        cls.driver.quit()
        # Print summary
        passed = cls.results.count("PASS")
        failed = cls.results.count("FAIL")
        print(f"\nTest Summary: {passed} passed, {failed} failed")
        super().tearDownClass()

    def test_cards_page_positive(self):
        try:
            driver = self.driver
            driver.get(f"{self.live_server_url}/cards/")
            assert "Shop" in driver.page_source
            self.results.append("PASS")
        except AssertionError:
            self.results.append("FAIL")
            raise

    def test_cards_page_negative(self):
        try:
            driver = self.driver
            driver.get(f"{self.live_server_url}/cards/")
            assert "NonExistentCard" not in driver.page_source
            self.results.append("PASS")
        except AssertionError:
            self.results.append("FAIL")
            raise
