import requests
import html
import sys
import pathlib
import re

URL = "https://adventofcode.com/{}/day/{}"

def scrape_code_blocks(url) -> list[str]:
    res = requests.get(url)
    if not res.ok:
        print(f"Error fetching: {url}")
        exit(0)

    return [html.unescape(x.strip('\n')) for x in re.findall(r"<pre><code>(.*?)</code></pre>", res.text, flags=re.DOTALL)]

args = sys.argv

if len(args) < 3:
    print("Usage: python3 scrape_inputs.py <YEAR> <DAY> <OUTPUT_DIR>")
    exit(0)

year = args[1]
day = args[2]
output_dir = pathlib.Path(args[3])

if not output_dir.is_dir():
    print(f"{output_dir} is not a dir")
    exit(0)

for id, input in enumerate(scrape_code_blocks(URL.format(year, day))):
    filename = pathlib.Path(args[3] + f"/sample_{id}.txt")
    with open(filename, "w") as ofile:
        ofile.write(input)

#
#   inputs differ by user so a regular get is not enough
#
# input_url = URL.format(year, day) + "/input"
# res = requests.get(input_url)
# if not res.ok:
#     print(f"Error fetching: {input_url}")
#     exit(0)

# filename = pathlib.Path(args[3] + "/input.txt")
# with open(filename, "w") as ofile:
#     ofile.write(res.text)
