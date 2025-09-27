from services.requests_util import getCall, parallel
import asyncio


class PokemonService:

    def __init__(self):
        self.base_url = "https://pokeapi.co/api/v2"
        self.pokemonAbilitymap = {}
        self.pokemonDescriptionMap = {}
        self.pokemonUrlMaps = {}

    def getTop100Pokemons(self):

        if len(self.pokemonUrlMaps) > 0:
            return [{"name": k, "url": v} for k, v in self.pokemonUrlMaps]
        results = getCall(f"{self.base_url}/pokemon?limit=100&offset=0")
        # print("RESULTS", results)
        resultsArr = results["results"]
        # print("RESULTS", resultsArr)
        for result in resultsArr:
            self.pokemonUrlMaps[result["name"]] = result["url"]
        print("DICT", self.pokemonUrlMaps)
        return resultsArr

    def getPokemonDescription(self, name: str):
        url = self.pokemonUrlMaps.get(name, "")
        print("URL", url)
        if url == "":
            self.getTop100Pokemons()
            url = self.pokemonUrlMaps.get(name, "")
            print("URL", url)

        data = getCall(url)
        self.pokemonAbilitymap[name] = data["abilities"]
        self.pokemonDescriptionMap[name] = data
        return data

    def getPokemonAbility(self, name: str):
        abilities = self.pokemonAbilitymap.get(name, [])
        if len(abilities) == 0:
            self.getPokemonDescription(name)
            abilities = self.pokemonAbilitymap.get(name, [])
        abilityUrls = list(map(lambda d: d["ability"]["url"], abilities))
        print("Ability Urls", abilityUrls)
        dataArr = asyncio.run(parallel(abilityUrls))
        print("DATAarr", dataArr)
        result = []
        for data in dataArr:
            res = {}
            effect_entries = data["effect_entries"]
            flavor_text_entries = data["flavor_text_entries"]

            res["effect"] = []
            for effect_entry in effect_entries:
                if effect_entry["language"]["name"] == "en":
                    res["effect"].append(effect_entry.get("effect", ""))

            res["flavor_text"] = []
            for flavour_text_entry in flavor_text_entries:
                if flavour_text_entry["language"]["name"] == "en":
                    res["flavor_text"].append(
                        flavour_text_entry.get("flavor_text", ""))
            res["flavor_text"] = list(set(res["flavor_text"]))

            result.append(res)
        return result


# if __name__ == "__main__":
#     ps = PokemonService()
#     print(ps.getPokemonAbility("venusaur"))
