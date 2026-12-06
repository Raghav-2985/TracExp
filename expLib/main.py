import json 
import os

def buildStorageFolder():
    folderPath ="memory/"
    if not os.path.exists(folderPath):
        os.mkdir(folderPath)

class dtman():
    buildStorageFolder()
    def __init__(self):
        self.mem = {"id":{}}
        self.id = 0
    def add_entry(self , desc , amnt):
        self.desc = desc
        self.amnt = amnt
        template = {"description":desc , "amount":amnt}
        self.mem["id"][self.id] = template
        self.id = self.id +1
        with open("memory/data.json",'a') as data:
            data.write(json.dumps(self.mem , indent=4))
        return f"With id {self.id}, {desc} of {amnt} added Successfully"
    
    def show(self):
        with open("memory/data.json") as data:
            info = data.read()
        return info

    def del_entry(self, Id):
        self.id = Id
        try:
            del self.mem["id"][Id]
        except KeyError:
            print("Id not found. Please enter a valid id or check the full expense list")

    

        