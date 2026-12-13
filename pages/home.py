class Homepage:
    def __init__(self, page):
        self.page = page
        self.searchBox = page.get_by_role("searchbox", name="Search Amazon.in")
        self.goBtn = page.get_by_role("button", name="Go", exact=True)

    def fillTheDataInSeachBox(self):
        self.searchBox.fill("iphone")
        
    def clickOnGoButton(self):
        self.goBtn.click()
