from strands import Agent
# from models.llama_model import getModel
from models.qwen3_model import getModel
from tools import pokemon_tools

agent = Agent(tools=[pokemon_tools.getTop100Pokemons,
              pokemon_tools.getPokemonDescription, pokemon_tools.getPokemonAbilities], model=getModel())

response = agent(
    "Get the ability of 3rd pokemon in top 100 list")
