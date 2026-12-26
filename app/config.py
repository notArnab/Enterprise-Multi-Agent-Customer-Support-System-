from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    AWS_ACCESS_KEY: str = ''
    AWS_SECRET_ACCESS_KEY: str = ''
    AWS_SESSION_TOKEN: str = ''
    AWS_REGION: str = 'us-east-1'
    BEDROCK_CHAT_MODEL: str = 'amazon.nova-lite-v1:0'
    BEDROCK_EMBED_MODEL: str = 'amazon.titan-embed-text-v2:0'
    PINECONE_API_KEY: str = ''
    PINECONE_INDEX: str = 'enterprise-multi-agent'
    PINECONE_CLOUD: str = 'aws'
    PINECONE_REGION: str = 'us-east-1'
    DATABASE_URL: str = ''
    RIUS_API_KEY: str = ''
    RIUS_SERVICE_NAME: str = 'enterprise-multi-agent'
    RIUS_CAPTURE_CONTENT: bool = False
    ENABLE_NEMO: bool = True
    model_config = SettingsConfigDict(env_file='/Users/arnabchatterjee/Documents/Enterprise-Multi-Agent-Customer-Support-System-/.env', extra='ignore')

    
settings=Settings()