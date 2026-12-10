from APIRequest import APIRequest
class Transportation:
        
        def fetch_departures_for_a_stop_id(self,details_list,stop_id):
            url = "https://transport.integration.sl.se/v1/sites/"+str(stop_id)+"/departures?forecast=50"
            self.apiRequest = APIRequest()
            val = self.apiRequest.get_json(url)
            if not val:
                return []

            for i, departure in enumerate(val['departures']):
                if i < 30:
                    truncated_destination = departure['destination'].split()[0]
                    if(truncated_destination == ""):
                        continue
                    else:
                        if "Danderyds" in truncated_destination:
                            details_list.append(["  🚌 Danderyds", departure['display']])
                        if "Stockholm" in truncated_destination:
                            details_list.append(["🚂 Stockholm", departure['display']])                        
                else:
                    break
            return details_list
        
        def get_sl_details(self):
            details_list = []
            details_list = self.fetch_departures_for_a_stop_id(details_list,2232) #For viggbyholm Trafikplats
            details_list = self.fetch_departures_for_a_stop_id(details_list,9668) # For Galopfaltet
            return details_list
