from selene import browser, be, have


def test_positive_search(open_browser):
    browser.open('/')
    browser.element('[name="q"]').should(be.blank).type('qa.guru').press_enter()
    browser.element('html').should(have.text('Курсы тестировщиков'))


def test_negative_search(open_browser):
    browser.open('/')
    browser.element('[name="q"]').should(be.blank).type('///').press_enter()
    browser.element('body').should(have.text('ничего не найдено'))


