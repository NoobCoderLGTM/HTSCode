import json

from src.model.country import Country


def get_htc_data(country: Country, chapter_no):
    ## TODO: Please change this according to your folder location
    file_loc = f"/Users/tkumabhi/PycharmProjects/US_HTC_Code/src/data/{country.value}/chapter_{chapter_no}.json"

    with open(file_loc, "r") as file:
        data = json.load(file)
        return data