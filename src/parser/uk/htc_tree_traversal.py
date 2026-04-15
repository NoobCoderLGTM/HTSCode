###
# HTC code JSON data is structured is represented differently by the
# API we are calling for UK
# API returns a list of HS8 entity containing all level(HS2, 4, 6) of desc
###
import re


def htc_tree_traversal(data):
    final_res = []

    running_HS6 = ""
    for entity in data['value']:
        hs8_code = entity['Cn8Code']
        hs6_code = entity['Hs6Code']

        hs2_desc = entity['Hs2Description']
        hs4_desc = entity['Hs4Description']
        hs6_desc = entity['Hs6Description']
        hs8_desc = entity['Cn8LongDescription']

        if not __validate_code__(hs8_code, 8) or not __validate_code__(hs6_code, 6):
            continue

        if hs6_code != running_HS6:
            running_HS6 = hs6_code
            final_res.append({
                'code': hs6_code,
                'desc': __add_desc__(__add_desc__(hs2_desc, hs4_desc), hs6_desc)
            })

        final_res.append({
            'code': hs8_code,
            'desc': __add_desc__(__add_desc__(__add_desc__(hs2_desc, hs4_desc), hs6_desc), hs8_desc)
        })

    return final_res


def __validate_code__(hs_code, level):
    if hs_code is None or hs_code == '':
        return False

    if level == 2:
        return re.fullmatch(r"^\d{2}$", hs_code)

    if level == 4:
        return re.fullmatch(r"^\d{4}$", hs_code)

    if level == 6:
        return re.fullmatch(r"^\d{6}$", hs_code)

    if level == 8:
        return re.fullmatch(r"^\d{8}$", hs_code)

def __add_desc__(cur, to_add):
    if to_add is None or to_add == '':
        return cur

    return cur + "\n" + to_add





