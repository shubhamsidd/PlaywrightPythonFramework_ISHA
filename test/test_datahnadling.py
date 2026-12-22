import json
import os
from dotenv import load_dotenv
import pytest
import csv
from openpyxl import load_workbook


def test_jason():
    with open ("data\creds.json") as data:
        finalOutput = json.load(data)
        print(finalOutput["negitiveCreds"]["username"])


def test_csvhandling():
    with open('data\credentails.csv') as data:
        finalOutput = csv.DictReader(data)

        li = []
        for i in finalOutput:
            li.append(i)
        # print(li)
        print(li[2]["username"])


# @pytest.mark.dh
def test_excel():
    workbook = load_workbook('data\sample_creds.xlsx')
    sheetdata = workbook["Sheet2"]
    li = []

    for row in sheetdata.iter_rows(min_row=2, values_only=True):
        li.append(row)

    print(li)

# @pytest.mark.dh
def test_excel_write():
    workbook = load_workbook('data\sample_creds.xlsx')
    sheetData = workbook["Sheet2"]
    # sheetData.delete_rows(5, sheetData.max_row)
    # sheetData.append(["test12", "value1"])
    # workbook.save('data\sample_creds.xlsx')

    # li = [[1,2],[2,3],[3,3]]
    # for i in li:
    #     sheetData.append(i)

    # sheetData["A4"] = "playwright"
    sheetData["A10"] = "=SUM(A7:A9)"
    workbook.save('data\sample_creds.xlsx')

# @pytest.mark.dh
def test_CLI():
    username = os.getenv("nov3Username")
    password = os.getenv("nov3Password")
    print(username)
    print(password)


# pip isntall python-dotenv
@pytest.mark.dh
def test_env():
    load_dotenv(".env.dev")
    print(os.getenv("nov3Username_env"))
    print(os.getenv("nov3Password_env"))
    print(os.getenv("nov3url_rnv"))
    # print(username)
    # print(password)