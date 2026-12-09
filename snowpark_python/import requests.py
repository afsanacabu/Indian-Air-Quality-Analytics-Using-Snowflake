import requests

url = "https://api.data.gov.in/resource/3b01bcb8-0b14-4abf-b6f2-c1bfd384ba69"

try:
    response = requests.get(
        url,
        params={
            "api-key": "579b464db66ec23bdd0000015f1a90e30d664fde75d51bce42346c7f",
            "format": "json",
            "limit": 1
        },
        timeout=(15, 60)
    )

    print("Status:", response.status_code)
    print("Final URL:", response.url)
    print("Response:", response.text[:1000])

except requests.exceptions.RequestException as e:
    print("Error:", repr(e))