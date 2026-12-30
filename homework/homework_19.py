# Получение селекторов для элементов на сайте
#
# Левое меню
#
# 1. Элемент "Search"
# input[placeholder="Search"] или //input[@placeholder="Search"]
#
# 2. Кнопка "Dashboard"
# //a[@href="/web/index.php/dashboard/index"]
# или a.oxd-main-menu-item[href="/web/index.php/dashboard/index"]
#
# 3. Элемент "Свернуть левое меню"
# //button[contains(@class, "oxd-main-menu-button")]
#
#
# Верхнее меню
#
# 4. Элемент "Upgrade"
# //button[@class="oxd-glass-button orangehrm-upgrade-button"]
# или button.oxd-glass-button.orangehrm-upgrade-button
#
# 5. Элемент "Профиль"
# //span[@class="oxd-userdropdown-tab"]
#
#
# Центральное окно
#
# 6. Элемент "My Actions"
# //p[text()="My Actions"]/../../..

# 7. Элемент "Значок Настройки"
# //i[contains(@class, "orangehrm-leave-card-icon")
# and contains(@class, "oxd-icon bi-gear-fill")]

# 8. Элемент "Engineering"
# //*[@title="Engineering"]
