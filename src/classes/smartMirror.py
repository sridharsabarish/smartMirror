import json
import requests
from datetime import datetime
from flask import Flask, render_template_string
import os
from dotenv import load_dotenv, find_dotenv
from classes.buildHtml import buildHtml
from APIRequest import APIRequest
from loguru import logger
import sys
import time
from classes.InventoryTracking import InventoryTracking
from classes.Transportation import Transportation

logger.remove()
logger.add(sys.stdout, format="{time} | {level} | {message}", serialize=True)
logger.add("logs.json", serialize=True)




class smartMirror:
    name = []
    apiRequest = APIRequest();

    def build_web_page(self):
        webpage = buildHtml();
        transportationObj = Transportation()
        out = transportationObj.get_sl_details()
        if not out:
            return webpage.buildErrorCase(out)
        
        now = datetime.now()
        current_time = now.strftime("%H:%M")
        date_today=datetime.today().strftime('%d-%m-%y')
        
        # Weather Segment
        html = webpage.build_UI(out,current_time,date_today,names=self.names)
        return html
    def __init__(self):
        self.names=[]    
        outjson=InventoryTracking.get_overdue()
        if outjson:
            size_of_inv=len(outjson['inventory'])
            for i in range(0,size_of_inv):
                self.names.append(outjson['inventory'][i]['name'])     
                pass

