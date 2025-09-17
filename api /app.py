#API KLICI
import requests
import pprint
#baseUrl="https://www.google.com/"
#klic = requests.get(baseUrl)

#print(klic) koda odgovora
#print(klic.text) # raw odgovor - string

#api klic z json odgovorom
"""
baseUrl= "https://api.chucknorris.io/jokes/random"
for i in range(10):
    klic= requests.get(baseUrl)
    #preverimo .text da je 100% json
    js = klic.json()
    #pprint.pprint(js)
    print(js.get("value"))
"""

"""

baseUrl = "https://api.nationalize.io/?name="
ime = "Matic"

klic = requests.get(baseUrl + ime).json()

print(f"{klic.get('count')=}")
print(f"{klic.get('name')=}")

drzave = klic.get("country")  # Fixed: "county" -> "country"
for d in drzave:
    print(d.get("country_id"))  # Fixed: "county_id" -> "country_id"
    print(d.get("probability"))
"""

baseUrl= "https://dog.ceo/api/breeds/image/random"
klic = requests.get(baseUrl)

if klic.status_code == 200:
    podatki = klic.json()
    print(podatki)
    print("URL slike psa:", podatki['message'])
else:
    print("Napaka pri klicu API-ja:", klic.status_code)