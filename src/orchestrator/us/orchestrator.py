import json
from datetime import datetime
from pathlib import Path

from src.data_ingestor.htc_data_api_caller import get_htc_data as data_fetcher_via_api
from src.data_ingestor.htc_data_file_reader import get_htc_data as data_fetcher_via_file
from src.parser.htc_tree_traversal import htc_tree_traversal
from src.model.country import Country

###
### For US
###

chapters_count = 99

final_res = []

for index in range(1, chapters_count + 1):
    print(f"chapter {index} started....")

    data = None
    if index < 98:
        data = data_fetcher_via_api(Country.US, index)
    else:
        data = data_fetcher_via_file(Country.US, index)

    parsed_data = htc_tree_traversal(data)

    final_res.extend(parsed_data)

    print(f"chapter {index} completed....")

BASE_DIR = Path(__file__).resolve().parents[3]  # go to project root
output_dir = BASE_DIR / "output" / "us"

output_dir.mkdir(parents=True, exist_ok=True)
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

output_filename = output_dir / f"us_data_{timestamp}.json"

with open(output_filename, "w") as f:
    json.dump(final_res, f)
    print(f"Written output in {output_filename}")




