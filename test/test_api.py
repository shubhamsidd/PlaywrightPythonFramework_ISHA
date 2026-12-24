from playwright.sync_api import sync_playwright, Playwright

from utils.dataHandling import jsonHandling



def getAToken():
    with sync_playwright() as p:
        # browser = p.chromium.launch()
        context = p.request.new_context()
        response = context.get("endPoint")
        return response.json()["key"]
        # page = context.new_page()


def test_getApi2(playwright: Playwright):
    context = playwright.request.new_context()
    # response = context.get('https://dummyjson.com/product')
    # token = getAToken()
    # response = context.get('https://dummyjson.com/product', headers={"Authorization": f"bearer {token}"})
    response = context.get('https://dummyjson.com/product', headers={"x-api-key": "123457i6759865"})
    assert response.status==200
    output = response.json()
    assert output["products"][0]["title"]=="Essence Mascara Lash Princess"


def test_getApi3(playwright: Playwright):
    context = playwright.request.new_context(http_credentials={"username":"test","password":"ps1234"})
    response = context.get('https://dummyjson.com/product')
    assert response.status==200
    output = response.json()
    assert output["products"][0]["title"]=="Essence Mascara Lash Princess"


def test_postApi(playwright: Playwright):
    context = playwright.request.new_context(http_credentials={"username":"test","password":"ps1234"})
    body = jsonHandling("data\\productCreation.json")
    response = context.post('https://dummyjson.com/products/add', data=body)
    assert response.status==201
    output = response.json()
    assert output["products"][0]["title"]=="Essence Mascara Lash Princess"