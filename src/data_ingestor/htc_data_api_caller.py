import requests

from src.model.country import Country


###
# This provides htc data in json format
# If any issue, empty list will be returned
###
def get_htc_data(country: Country, chapter_no):
    chapter_no = str(chapter_no)
    if len(chapter_no) == 1:
        chapter_no = '0' + chapter_no

    ## HTC US data url
    url = __get_url__(country, chapter_no)

    print(f"Calling url : {url}")

    response = requests.get(url)

    if response.status_code == 200:
        return response.json()
    else:
        print(f"Failed response from {url}: {response}")
        return []


def __get_url__(country:Country, chapter_no):
    if country == Country.US:
        return f"https://hts.usitc.gov/reststop/getRates?htsno={chapter_no}&keyword={chapter_no}"
    elif country == Country.UK:
        return f"https://api.uktradeinfo.com/Commodity?$filter=Hs2Code%20eq%20%27{chapter_no}%27"
    return ""
