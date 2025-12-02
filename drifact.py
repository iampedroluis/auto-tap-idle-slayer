# drifact.py
import json
from appium import webdriver
from appium.options.android import UiAutomator2Options  # type: ignore

class DriverFactory:
    _driver = None

    @classmethod
    def get_driver(cls, config_path: str = "capabilities.json"):
        if cls._driver is None:
            cls._driver = cls._create_driver(config_path)
        return cls._driver

    @classmethod
    def _create_driver(cls, config_path: str):
        # Carga las capabilities desde JSON
        with open(config_path, "r") as f:
            caps = json.load(f)

        options = UiAutomator2Options().load_capabilities(caps)
        driver = webdriver.Remote("http://127.0.0.1:4725", options=options)  #type: ignore
        return driver

    @classmethod
    def quit_driver(cls):
        if cls._driver:
            try:
                cls._driver.quit()
            finally:
                cls._driver = None
