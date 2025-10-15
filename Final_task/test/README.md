Оглавление
Описание
Структура
Инструкция по работе с тестами
Стек технологий
Установка библиотек
Описание
Финальная работа по ручному тестированию: <ссылка>
https://svistunova.yonote.ru/share/519443a5-eaa7-4b3e-b15d-f0d344049276

Автотесты для сайта туроператора FUN&SUN.

Сайт: https://fstravel.com/

Функционал:

Поиск туров
Проверка заголовков страниц
Структура

test - тест

test/test_api.py
test/test_ui.py
pytest.ini - маркеры для запуска pytest

README.md - отчет-инструкция к работе

config.py - конфигурации

requirements.txt - зависимости

Инструкция по работе с тестами
Подготовка:

Запускаем PyCharm
Нажимаем Ctrl+Shift+P, чтобы открыть командную панель
Клонируем репозиторий git clone <ссылка на проект>
Создаем и активируем виртуальное окружение python -m venv venv venv\Scripts\activate
Устанавливаем зависимости из файла requirements.txt. Команда pip install -r requirements.txt
Запуск API тестов:

Команда pytest tests/test_api.py --alluredir=./allure_result_api

После завершения тестирования вводим команду allure serve allure_result_api для просмотра отчета о тестировании
Запуск UI тестов:

Команда pytest tests/test_ui.py --alluredir=./allure_result_ui
После завершения тестирования вводим команду allure serve allure_result_ui для просмотра отчета о тестировании
Запуск всех тестов:

Команду pytest --alluredir=./allure_result_all
После завершения тестирования вводим команду allure serve allure_result_all для просмотра отчета о тестировании
Стек технологий
pytest - основная библиотека для написания и выполнения тестов.
selenium - библиотека для автоматизации UI тестирования.
requests - библиотека для работы с HTTP-клиентом, используемая для API тестирования.
allure - библиотека для генерации отчетов о выполнении тестов.