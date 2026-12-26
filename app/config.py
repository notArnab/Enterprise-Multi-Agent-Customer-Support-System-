from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field

class Settings(BaseSettings):
    AWS_ACCESS_KEY: str = ''
    AWS_SECRET_KEY: str = ''
    AWS_SESSION_TOKEN: str = ''
    AWS_REGION: str = 'us-east-1'
    BEDROCK_CHAT_MODEL: str = 'amazon.nova-2-lite-v1:0'
    BEDROCK_EMBED_MODEL: str = 'amazon.titan-embed-text-v2:0"'
    PINECONE_API_KEY: str = ''
    PINECONE_INDEX: str = 'enterprise-multi-agent'
    PINECONE_CLOUD: str = 'aws'
    PINECONE_REGION: str = 'us-east-1'
    DATABASE_URL: str = ''
    rius_api_key: str = ''
    rius_service_name: str = 'enterprise-multi-agent'
    rius_capture_content: bool = False
    enable_nemo: bool = True
    model_config = SettingsConfigDict(env_file='/Users/arnabchatterjee/Documents/Enterprise-Multi-Agent-Customer-Support-System-/.env', extra='ignore')

    
settings=Settings()