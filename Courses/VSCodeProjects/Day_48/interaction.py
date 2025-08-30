from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
from time import sleep, time


chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option('detach', True)

driver = webdriver.Chrome(options=chrome_options)
driver.get('https://ozh.github.io/cookieclicker/')


sleep(2)

cookie = driver.find_element(By.ID, value='bigCookie')

item_ids = [f'product{i}' for i in range(18)]

wait_time = 5
timeout = time() + wait_time
five_min = time() + 60 * 5

while True:
    cookie.click()

    if time() > timeout:
        try:
            cookies_element = driver.find_element(By.ID, value='cookies')
            cookie_text = cookies_element.text

            cookie_count = int(cookie_text.split()[0].replace(',', ''))

            products = driver.find_elements(By.CSS_SELECTOR, value='div[id^="product"]')

            best_item = None
            for product in reversed(products):
                if 'enabled' in product.get_attribute('class'):
                    best_item = product
                    break

            if best_item:
                best_item.click()
                #print(f'Bought item: {best_item.get_attribute('id')}')


        except (NoSuchElementException, ValueError):
            print('Couldn`t find cookie count or items')

        timeout = time() + wait_time

    if time() > five_min:
        try:
            cookies_element = driver.find_element(By.ID, value='cookies')
            print(f"Final result: {cookies_element.text}")
        except NoSuchElementException:
            print('Couldn`t get final cookie count')
        break






# article_count = driver.find_element(By.XPATH, value='//*[@id="articlecount"]/ul/li[2]/a[1]')
# print(article_count.text)

# article_count = driver.find_element(By.CSS_SELECTOR, value='#articlecount ul li a')
# print(article_count.text)

# all_portals = driver.find_element(By.LINK_TEXT, value='Content portals')
# all_portals.click()

# search = driver.find_element(By.NAME, value='search')
# search.send_keys('Python')
# search.send_keys(Keys.ENTER)

# fname = driver.find_element(By.NAME, value='fName')
# fname.send_keys('test1')

# lname = driver.find_element(By.NAME, value='lName')
# lname.send_keys('test2')

# email = driver.find_element(By.NAME, value='email')
# email.send_keys('test4@gmail.com')

# button_form = driver.find_element(By.CSS_SELECTOR, value='form button')
# button_form.click()


# driver.quit()