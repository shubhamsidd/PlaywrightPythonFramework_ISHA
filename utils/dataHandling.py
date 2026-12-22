import json


def jsonHandling(filePath):
    with open(filePath) as data:
            finalOutput = json.load(data)
            return finalOutput