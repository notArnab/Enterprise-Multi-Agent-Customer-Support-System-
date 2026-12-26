"""Build AWS Bedrock clients from .env settings (no terminal exports needed)."""
import boto3
from app.config import settings

def bedrock_runtime_client():
    kwargs = {"region_name": settings.AWS_REGION}
    if settings.AWS_ACCESS_KEY and settings.AWS_SECRET_KEY:
        kwargs["aws_access_key_id"] = settings.AWS_ACCESS_KEY
        kwargs["aws_secret_access_key"] = settings.AWS_SECRET_KEY
        if settings.AWS_SESSION_TOKEN:
            kwargs["aws_session_token"] = settings.AWS_SESSION_TOKEN
    elif settings.AWS_ACCESS_KEY or settings.AWS_SECRET_KEY:
        raise ValueError("Set both AWS_ACCESS_KEY and AWS_SECRET_KEY in .env")
    return boto3.client("bedrock-runtime", **kwargs)