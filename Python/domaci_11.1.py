# import requests

# r = requests.get('http://api.open-notify.org/iss-now.json')
# print(r.json())

import requests

def get_space_station() -> dict:
    r = requests.get('http://api.open-notify.org/iss-now.json')
    r.raise_for_status()

    position = r.json()['iss_position']
    return {
        'latitude': float(position['latitude']),
        'longitude': float(position['longitude'])
    }

get_space_station()

###############################################################################################

import requests

def get_universities(country: str) -> list:
    r = requests.get('http://universities.hipolabs.com/search', params={'country': country})
    r.raise_for_status()

    # print(r.json()[0])

    return [uni['name'] for uni in r.json()]


get_universities('Serbia')

###############################################################################################

# import requests
# from pprint import pprint

# r = requests.get('https://api.frankfurter.dev/v2/rates', params={'base': 'EUR', 'quotes': 'RSD'})
# data = r.json()

# pprint(data)


import requests

def get_exchange_rate(base: str, target: str) -> float:
    params = {
        'base': base,
        'quotes': target
    }
    r = requests.get('https://api.frankfurter.dev/v2/rates', params=params)
    r.raise_for_status()

    return r.json()[0]['rate']


get_exchange_rate("EUR", "RSD")   # 117.63


###############################################################################################