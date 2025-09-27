from strands.models.ollama import OllamaModel


def getModel():
    return OllamaModel(
        host='http://localhost:11434/',
        model_id='llama3.2'
    )
