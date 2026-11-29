
try:
    from .APIRequest import APIRequest, MQTT
    from .buildHtml import buildHtml
except ImportError:
    from APIRequest import APIRequest, MQTT
    from buildHtml import buildHtml
from datetime import datetime
import pprint
from loguru import logger
import sys

class LIGHT:
    def __init__(self,NAME=""):
        self.state = 0
        self.name = NAME
    def ON(self):
        self.state = 1;
        return self.state


    
class smartMirror:

    BUSES_URL="https://transport.integration.sl.se/v1/sites/2232/departures?forecast=100"
    TRAINS_URL="https://transport.integration.sl.se/v1/sites/9668/departures?forecast=100" 

    buses = {}
    trains = {}
    poem  = {}
    soil = {}

    def __init__(self):
        self.mqttObj = MQTT()
        self.APIRequestObj = APIRequest()

    def call_inventory_api(self,mode):
        try:
            mqttObj = MQTT()
            out = mqttObj.listen_to_mqtt(mode)
            return out
        except Exception as e:
            logger.error(f"Error in inventory API call: {e}")
            return {"inventory": []}
    
    def call_soil_api(self):
        out = self.mqttObj.listen_to_mqtt("soil")
        self.soil = {"status":"NA"}
        return self.soil
    def get_all_unique_destination(self,departures):
        unique_destination = set()
        for departure in departures:
            unique_destination.add(departure["destination"])
        print(unique_destination)
        return unique_destination
    def get_all_times_for_a_destination(self,destination,departures):
        all_times = []
        for departure in departures:
            if departure['destination'] == destination:
                print(departure['display'])
                all_times.append(departure['display'])

        return all_times

    def get_sl_details(self):
        """Fetch and process SL transport details (buses and trains)"""
        details_list = []
        
        # Get buses
        buses_data = self.get_buses()
        if buses_data and 'departures' in buses_data:
            for departure in buses_data['departures']:
                truncated_destination = departure['destination'].split()[0]
                logger.debug(truncated_destination)
                if truncated_destination and "Danderyds" in truncated_destination:
                    details_list.append(["  🚌 Dand", departure['display']])
        
        # Get trains
        trains_data = self.get_trains()
        if trains_data and 'departures' in trains_data:
            for departure in trains_data['departures']:
                dest = departure['destination']
                logger.debug(dest)
                if "Stockholm" in dest:
                    details_list.append(["🚂 Stockholm", departure['display']])
        
        return details_list

    def call_sl_api(self,mode):
        # TODO: Implement more
        out = {}
       
        if mode =="buses":
            
            try:
                out = self.APIRequestObj.get_json(self.BUSES_URL)
                AllDepartures = out['departures']
                #pprint.pp(AllDepartures)
            except:
                print("error occured")
            finally:
                return out
            

            pprint.pp(out['departures'])
            
            return out
            return {"Buses":[5,10,15,20]}
        if mode == "trains":
   
            try:
                out = self.APIRequestObj.get_json(self.TRAINS_URL)
                AllDepartures = out['departures']
                #pprint.pp(AllDepartures)
            except:
                print("error occured")
            finally:
                return out
    

    def make_api_call(self,url):
        out={}
        try:
            out = self.APIRequestObj.get_json(url)
            #print(out)
        except:
            print("Some Error Occured")
        finally:
            return out        

    def make_api_call_xml(self,url):
        out={}
        try:
            out = self.APIRequestObj.get_xml(url)
            #print(out)
        except:
            print("Some Error Occured")
        finally:
            return out           


    def call_poetry_db_api(self):
        # To Implement more
        
        out = {}
        try:
            POETRY_DB_URL="https://poetrydb.org/random"
            out = self.make_api_call(url=POETRY_DB_URL)
            print(out)
        except:
            print("Some Error Occured in call_poetry_db_api")
        finally:
            return out

    def get_soil_health(self):
        
        try:
            self.call_soil_api()
            
        except:
            return 1
        finally:
            return 0;
    def get_buses(self):
        try:
            return self.call_sl_api(mode="buses") or {}
        except Exception as e:
            logger.error(f"Error fetching buses: {e}")
            return {}

    def get_trains(self):
        try:
            return self.call_sl_api(mode="trains") or {}
        except Exception as e:
            logger.error(f"Error fetching trains: {e}")
            return {}


    def get_poem(self):
        try:
            self.poem=self.call_poetry_db_api()
        except:
            return 1;
        finally:
            return self.poem    
        
    def get_temperature(self,room):
        if room =="living_room" or room =="bed_room":
            mqttObj = MQTT()
            output = mqttObj.listen_to_mqtt(room);
            return output
            return {"temperature":30, "humidity":20}
        
    def get_date(self):
        # To Implement
        from datetime import datetime
        today = datetime.now()
        return {"day":today.day,"hour":today.hour,"minute":today.minute, "week":today.isocalendar()[1]}
    
    def get_overdue(self):
        try:
            out = self.call_inventory_api("overdue")
            return out
        except Exception as e:
            logger.error(f"Error getting overdue items: {e}")
            return {"inventory": []}
    

    def get_news(self):
        BBC_TOP_STORIES_URL = "https://feeds.bbci.co.uk/news/rss.xml"
        out = self.make_api_call(url=BBC_TOP_STORIES_URL)
        print(out)
        return out
    def add_overdue_to_mirror(self,json):
        # TODO: Implement Logic
        return True

    def build_web_page(self):
        """Build the complete web page with SL details, weather, and inventory"""
        webpage = buildHtml()
        out = self.get_sl_details()
        if not out:
            return webpage.buildErrorCase(out)
        
        now = datetime.now()
        current_time = now.strftime("%H:%M")
        date_today = datetime.today().strftime('%d-%m-%y')
        
        # Get overdue items for inventory
        overdue = self.get_overdue()
        names = []
        if overdue and 'inventory' in overdue:
            names = [item['name'] for item in overdue['inventory']]
        
        # Weather Segment
        html = webpage.build_UI(out, current_time, date_today, names=names)
        return html