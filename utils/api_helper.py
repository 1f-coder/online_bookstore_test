import requests
from config.settings import Config

class APIHelper:
    def __init__(self):
        self.base_url = Config.API_BASE_URL
        self.session = requests.Session()
        
    def get(self, endpoint, params=None, headers=None):
        url = f"{self.base_url}{endpoint}"
        response = self.session.get(url, params=params, headers=headers)
        return response
    
    def post(self, endpoint, json=None, data=None, headers=None):
        url = f"{self.base_url}{endpoint}"
        response = self.session.post(url, json=json, data=data, headers=headers)
        return response
    
    def put(self, endpoint, json=None, data=None, headers=None):
        url = f"{self.base_url}{endpoint}"
        response = self.session.put(url, json=json, data=data, headers=headers)
        return response
    
    def delete(self, endpoint, headers=None):
        url = f"{self.base_url}{endpoint}"
        response = self.session.delete(url, headers=headers)
        return response
