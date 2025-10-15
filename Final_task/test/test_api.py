import pytest
import allure
import requests

headers={"content-type":"application/json",
         "user-agent":"Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.0 Safari/605.1.15",
         "Cookie":"deviceUUID=9bd49d56-c9b4-4acb-a5dd-cdcfc09d0fa9"
         }


@allure.step("Поиск круиза")
def test_search_cruise():
    response = requests.get("https://api-cruises.fstravel.com/api/v1/client/companies?type=2&page=1&per_page=25", headers=headers)
    assert response.status_code == 200

@allure.step("Поиск авиаперелета")
def test_search_avia():
    response = requests.get( "https://prodmp.ru/client/userActivity?event=scroll",headers=headers )
    assert response.status_code == 200

@allure.step("Негативный поиск круиза")
def test_search_negative():
    response = requests.get("https://api-cruises.fstravel.com/api/v1/client/companies?type=iuiyr&page=1&per_page=25")
    assert response.status_code == 500

@allure.step("Поиск тура СПб-Мальдивы на 7 ночей")
def test_search_tour():
    body={"redirectUrl": "null",
    "session": "null",
    "deviceUUID": "00000000-0000-0000-0000-000000000000",
    "requestId": "null"
}
    response = requests.post("https://api.mindbox.ru/v1.1/redirect?version=1.0.737&transport=XmlHttpRequest",json=body, headers=headers)
    assert response.status_code == 200


@allure.step('Поиск командировки под ключ')
def test_search_komandirovki():
    response = requests.get(
        "https://uaas.yandex.ru/v1/exps/?client_id=metrika.76334092&url=https%3A%2F%2Ffstravel.com%2Fkomandirovki-pod-klyuc&i=VYPLZ8Uwdom-nKtDDCk-gGWdkVLjD3VOJ4INf6v5ViJuRtOYssdebuhQnSDBJgC2xIeZZwm82d_NZWdgy7QRWIsHJjA&duid=1760090744304425725" )
    assert response.status_code == 200


