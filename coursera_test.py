"""
Coursera Pin Carousel Test Automation
Test case to perform actions on Coursera website
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time


class CourseraPinCarouselTest:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)
        self.base_url = "https://www.coursera.org"
    
    def search_python_in_search_bar(self):
        """Search for 'python' in Coursera search bar"""
        try:
            # Click on search icon/bar
            search_input = self.wait.until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "input[placeholder*='What do you want to learn'], input[aria-label*='Search']"))
            )
            search_input.click()
            search_input.clear()
            search_input.send_keys("python")
            search_input.send_keys(Keys.RETURN)
            time.sleep(2)
            print("✓ Searched 'python' in search bar")
            return True
        except Exception as e:
            print(f"✗ Failed to search: {e}")
            return False
    
    def scroll_down(self):
        """Scroll down the page (Scrolling)"""
        try:
            # Smooth scroll
            self.driver.execute_script("window.scrollBy(0, 600);")
            time.sleep(1.5)
            print("✓ Scrolled down")
            return True
        except Exception as e:
            print(f"✗ Failed to scroll: {e}")
            return False
    
    def select_python_tutorial(self):
        """Select Python tutorial/course from results"""
        try:
            # Look for Python course cards
            courses = self.wait.until(
                EC.presence_of_all_elements_located((By.CSS_SELECTOR, "a[href*='learn/python'], a[href*='python']"))
            )
            
            if courses:
                # Click on first relevant Python course
                courses[0].click()
                time.sleep(2)
                print("✓ Selected Python tutorial/course")
                return True
            else:
                print("✗ No Python courses found")
                return False
        except Exception as e:
            print(f"✗ Failed to select tutorial: {e}")
            return False
    
    def click_login(self):
        """Click on 'Log In' button"""
        try:
            login_btn = self.wait.until(
                EC.element_to_be_clickable((By.LINK_TEXT, "Log In"))
            )
            login_btn.click()
            time.sleep(2)
            print("✓ Clicked on 'Log In'")
            return True
        except Exception as e:
            # Try alternative selectors
            try:
                login_btn = self.driver.find_element(By.CSS_SELECTOR, "a[href*='login'], button[data-e2e='header-login']")
                login_btn.click()
                time.sleep(2)
                print("✓ Clicked on 'Log In' (alternative)")
                return True
            except:
                print(f"✗ Failed to click login: {e}")
                return False
    
    def navigate_back(self):
        """Navigate back to previous page"""
        try:
            self.driver.back()
            time.sleep(2)
            print("✓ Navigated back")
            return True
        except Exception as e:
            print(f"✗ Failed to navigate back: {e}")
            return False
    
    def navigate_for_university(self):
        """Navigate to 'For University' section"""
        try:
            # Look for enterprise/university links
            university_link = self.wait.until(
                EC.element_to_be_clickable((By.LINK_TEXT, "For Enterprise"))
            )
            university_link.click()
            time.sleep(2)
            print("✓ Navigated to 'For University/Enterprise'")
            return True
        except Exception as e:
            # Try alternative - look in footer or menu
            try:
                university_link = self.driver.find_element(By.PARTIAL_LINK_TEXT, "University")
                university_link.click()
                time.sleep(2)
                print("✓ Navigated to 'For University' (alternative)")
                return True
            except:
                print(f"✗ Failed to navigate to university: {e}")
                return False
    
    def select_contact_us(self):
        """Select 'Contact Us' option"""
        try:
            # Scroll to footer
            self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(1)
            
            contact_us = self.wait.until(
                EC.element_to_be_clickable((By.LINK_TEXT, "Contact"))
            )
            contact_us.click()
            time.sleep(2)
            print("✓ Selected 'Contact Us'")
            return True
        except Exception as e:
            try:
                contact_us = self.driver.find_element(By.PARTIAL_LINK_TEXT, "Contact")
                contact_us.click()
                time.sleep(2)
                print("✓ Selected 'Contact Us' (alternative)")
                return True
            except:
                print(f"✗ Failed to select contact us: {e}")
                return False
    
    def select_carousel(self):
        """Interact with Carousel element (Pin Carousel)"""
        try:
            # Look for carousel/slider elements
            carousel = self.wait.until(
                EC.presence_of_element_located((By.CSS_SELECTOR, ".carousel, .slider, [class*='carousel'], [class*='Carousel']"))
            )
            
            # Try to interact - click next button if available
            try:
                next_btn = carousel.find_element(By.CSS_SELECTOR, "button[aria-label*='next'], .carousel-control-next")
                next_btn.click()
                time.sleep(1)
                print("✓ Interacted with Carousel (clicked next)")
            except:
                print("✓ Found Carousel element")
            
            return True
        except Exception as e:
            print(f"✗ Failed to select carousel: {e}")
            return False
    
    def exit_browser(self):
        """Close the browser"""
        try:
            self.driver.quit()
            print("✓ Browser closed")
            return True
        except Exception as e:
            print(f"✗ Failed to close browser: {e}")
            return False
    
    def run_test(self):
        """Execute the complete test case for Coursera"""
        print("\n" + "="*60)
        print("COURSERA PIN CAROUSEL TEST - Starting Test Execution")
        print("="*60 + "\n")
        
        try:
            # Navigate to Coursera
            self.driver.get(self.base_url)
            print(f"✓ Navigated to {self.base_url}\n")
            time.sleep(3)
            
            # Close any popups if present
            try:
                close_btn = self.driver.find_element(By.CSS_SELECTOR, "button[aria-label='Close'], .close")
                close_btn.click()
                time.sleep(1)
            except:
                pass
            
            # Execute test steps
            steps = [
                ("1. Search Python in Search Bar", self.search_python_in_search_bar),
                ("2. Scroll Down (Scrolling)", self.scroll_down),
                ("3. Select Python Tutorial", self.select_python_tutorial),
                ("4. Click on Log In", self.click_login),
                ("5. Navigate Back", self.navigate_back),
                ("6. Navigate For University", self.navigate_for_university),
                ("7. Select Contact Us", self.select_contact_us),
                ("8. Select Carousel", self.select_carousel),
            ]
            
            results = []
            for step_name, step_func in steps:
                print(f"\nExecuting: {step_name}")
                print("-" * 60)
                result = step_func()
                results.append((step_name, result))
                time.sleep(1)
            
            # Print summary
            print("\n" + "="*60)
            print("TEST EXECUTION SUMMARY")
            print("="*60)
            passed = sum(1 for _, result in results if result)
            total = len(results)
            
            print(f"\n📊 Results: {passed}/{total} steps passed")
            print(f"✓ Passed: {passed}")
            print(f"✗ Failed: {total - passed}\n")
            
            print("Detailed Results:")
            print("-" * 60)
            for step_name, result in results:
                status = "✓ PASS" if result else "✗ FAIL"
                print(f"{status} - {step_name}")
            
            print("\n" + "="*60 + "\n")
            
            # Overall status
            if passed == total:
                print("🎉 ALL TESTS PASSED!")
            elif passed >= total * 0.7:
                print("⚠️ MOST TESTS PASSED")
            else:
                print("❌ MULTIPLE TESTS FAILED")
            
        except Exception as e:
            print(f"\n✗ Test execution failed: {e}\n")
        finally:
            time.sleep(2)
            self.exit_browser()


def main():
    """Main function to initialize and run the Coursera test"""
    print("\n🚀 Initializing Coursera Test Automation...\n")
    
    # Configure Chrome options
    options = webdriver.ChromeOptions()
    options.add_argument('--start-maximized')
    options.add_argument('--disable-notifications')
    options.add_argument('--disable-popup-blocking')
    # options.add_argument('--headless')  # Uncomment for headless mode
    
    # Initialize driver with automatic ChromeDriver management
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    
    # Create test instance and run
    test = CourseraPinCarouselTest(driver)
    test.run_test()


if __name__ == "__main__":
    main()