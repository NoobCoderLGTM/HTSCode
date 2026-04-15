from src.model.htc_code_entity import HTCCodeEntity
from src.model.htc_code_response_entity import HTCCodeResponseEntity

legit_htc_code_length = [6, 8, 10]

###
# This logic is common and generic for parsing the HTC code JSON tree
# In every jurisdiction, HTC codes are structured in this format
# <HS-2>    desc
#       <HS-4>   desc
#              <HS-6>   desc
#                    <HS-8>   desc
#                          <HS-10>   desc
###
def htc_tree_traversal(data):
    stack = []
    final_res = []

    for entity in data:
        code = entity['htsno']
        desc = entity['description']
        level = int(entity['indent'])

        if len(stack) == 0:
            stack.append(HTCCodeEntity(
                code=code,
                desc=desc,
                level=level
            ))

        else:
            # get current level
            while len(stack) > 0 and stack[-1].level >= level:
                stack.pop()

            top_elem_description = stack[-1].desc if len(stack) > 0 else ''
            updated_description = top_elem_description + "\n" + desc if len(top_elem_description) > 0 else desc
            stack.append(HTCCodeEntity(
                code=code,
                desc=updated_description,
                level=level
            ))

        ## getting htc code length
        if len(code.replace(".", "")) in legit_htc_code_length:
            final_res.append(HTCCodeResponseEntity(code = stack[-1].code, desc = stack[-1].desc).to_json())


    return final_res
