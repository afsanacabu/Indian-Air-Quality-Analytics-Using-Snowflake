import requests
import json
from datetime import datetime
from snowflake.snowpark import Session
import sys
import pytz
import logging

# initiate logging at info level
logging.basicConfig(stream=sys.stdout, level=logging.INFO, format='%(levelname)s - %(message)s')

# Set the IST time zone
ist_timezone = pytz.timezone('Asia/Kolkata')

# Get the current time in IST
current_time_ist = datetime.now(ist_timezone)

# Format the timestamp
timestamp = current_time_ist.strftime('%Y_%m_%d_%H_%M_%S')

# Create the file name
file_name = f'air_quality_data_{timestamp}.json'

today_string = current_time_ist.strftime('%Y_%m_%d')

# Following credential has to come using secret whie running in automated way
def snowpark_basic_auth() -> Session:
    connection_parameters = {
       "ACCOUNT":"UK80612",
       "region":"AWS_AP_SOUTHEAST_7",
        "USER":"AFSANASHAHIN8295",
        "PASSWORD":"IznaMariyam123",
        "ROLE":"SYSADMIN",
        "DATABASE":"dev_db",
        "SCHEMA":"stage_sch",
        "WAREHOUSE":"load_wh"
    }
    # creating snowflake session object
    return Session.builder.configs(connection_parameters).create()



def get_air_quality_data(api_key, limit):
    api_url = (
    "https://api.data.gov.in/resource/"
    "3b01bcb8-0b14-4abf-b6f2-c1bfd384ba69"
)

    params = {
        'api-key': api_key,
        'format': 'json',
        'limit': limit
    }

    headers = {
        'accept': 'application/json'
    }

    try:
        response = requests.get(
            api_url,
            params=params,
            headers=headers,
            timeout=120
        )

        logging.info(f'Status Code: {response.status_code}')

        if response.status_code == 200:
            logging.info('Successfully received JSON data')

            json_data = response.json()

            logging.info('Writing JSON file locally')

            with open(file_name, 'w') as json_file:
                json.dump(json_data, json_file, indent=2)

            logging.info(f'File created: {file_name}')

            stg_location = '@dev_db.stage_sch.raw_stg/india/' + today_string + '/'

            sf_session = snowpark_basic_auth()

            logging.info('Uploading JSON file to Snowflake stage')

            sf_session.file.put(file_name, stg_location)

            logging.info('File uploaded successfully')

            lst_query = f'LIST {stg_location}{file_name}.gz'

            result_lst = sf_session.sql(lst_query).collect()

            logging.info(f'Stage file verification: {result_lst}')

            sf_session.close()

            return json_data

        else:
            logging.error(
                f'API Error: {response.status_code} - {response.text[:1000]}'
            )
            return None

    except requests.exceptions.RequestException as e:
        logging.error(f'API request failed: {e}')
        return None

    except Exception as e:
        logging.error(f'An error occurred: {e}')
        return None


# Replace 'YOUR_API_KEY' with your actual API key
api_key = '579b464db66ec23bdd0000015f1a90e30d664fde75d51bce42346c7f'


limit_value = 10
air_quality_data = get_air_quality_data(api_key, limit_value)