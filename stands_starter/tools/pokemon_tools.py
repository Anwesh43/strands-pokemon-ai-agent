from services.pokemon_service import PokemonService
from strands import Agent, tool

pokemonService = PokemonService()


@tool
def getTop100Pokemons():
    return pokemonService.getTop100Pokemons()


@tool
def getPokemonDescription(name: str):
    return pokemonService.getPokemonDescription(name)


@tool
def getPokemonAbilities(name: str):
    return pokemonService.getPokemonAbility(name)
