from playwright.sync_api import expect

class ResultsPage:
    def __init__(self,page):
        self.page = page
        self.resultsHeader = page.get_by_role("heading", name="Results", exact=True)

    def validateTheVisiblityOfResultText(self):
        expect(self.resultsHeader).to_be_visible(timeout=3000)
