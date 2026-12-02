import requests, json

url = "https://v2.jokeapi.dev/joke/christmas?amount=3"
response_json = requests.get(url).json() # Haal JSON uit response.

with open(r"6ICT_PROG_2026_2027\hfst_4 API\oefenmee\joke.json", "w") as fp:
    json.dump(response_json, fp,)

# Loop door de lijst onder de key "jokes"
for joke in response_json["jokes"]:
    if "joke" in joke:
        print(joke["joke"])     # De grap (1 deel)
    else:
        print(joke["setup"])    # De setup
        print(joke["delivery"]) # De punchline

