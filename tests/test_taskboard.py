import uuid

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


def wait(page):
    return WebDriverWait(page, 10)


def row(title):
    return (By.XPATH, f"//li[span[text()='{title}']]")


def button(title, cls):
    return (By.XPATH, f"//li[span[text()='{title}']]/button[@class='{cls}']")


def add_task(page):
    title = "selenium-" + uuid.uuid4().hex[:8]
    page.find_element(By.ID, "title").send_keys(title)
    page.find_element(By.ID, "add").click()
    wait(page).until(EC.visibility_of_element_located(row(title)))
    return title


def delete_task(page, title):
    wait(page).until(EC.element_to_be_clickable(button(title, "delete"))).click()
    wait(page).until(EC.invisibility_of_element_located(row(title)))


def test_title_and_student(page):
    assert page.title == "Task Board"
    assert "FA23-BCS-080" in page.find_element(By.ID, "student").text


def test_backend_and_database_status(page):
    wait(page).until(
        EC.text_to_be_present_in_element((By.ID, "status"), "database connected"))


def test_add_task(page):
    title = add_task(page)
    delete_task(page, title)


def test_mark_task_done(page):
    title = add_task(page)
    page.find_element(*button(title, "toggle")).click()
    wait(page).until(lambda d: "done" in d.find_element(*row(title)).get_attribute("class").split())
    delete_task(page, title)


def test_delete_task(page):
    title = add_task(page)
    delete_task(page, title)
    assert page.find_elements(*row(title)) == []
