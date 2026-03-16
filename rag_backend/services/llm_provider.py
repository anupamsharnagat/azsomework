from langchain_openai import AzureChatOpenAI, AzureOpenAIEmbeddings
from rag_backend.core.config import settings

def get_llm():
    """Simplified LLM getter using settings.get_secret."""
    return AzureChatOpenAI(
        azure_deployment=settings.azure_openai_deployment_name,
        azure_endpoint=settings.get_secret("endpoint_secret_name"),
        api_key=settings.get_secret("key_secret_name"),
        api_version=settings.azure_openai_api_version,
        temperature=0,
    )

def get_embeddings():
    """Simplified Embeddings getter using settings.get_secret."""
    return AzureOpenAIEmbeddings(
        azure_deployment=settings.azure_openai_embeddings_deployment_name,
        azure_endpoint=settings.get_secret("endpoint_secret_name"),
        api_key=settings.get_secret("key_secret_name"),
        api_version=settings.azure_openai_embeddings_api_version,
    )
