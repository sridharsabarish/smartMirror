from APIRequest import APIRequest
import requests
class InventoryTracking:


        def get_overdue():
            try:
                apirequest = APIRequest()
                response = apirequest.get_json("http://0.0.0.0:5003/inventory/overdue")
                return response
            except requests.exceptions.RequestException as e:
                logger.error(f"An error occurred: {e}")
                return None