"""
"""
import requests
if __name__ == "__main__":
    grit_page = requests.get("http://www.umbc.edu").text
    print(grit_page)
links = grit_page.split("</a>")

number_of_links = len(links)

print("Number of links on the webpage are:", number_of_links)
