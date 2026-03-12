import uuid
import boto3

from app.core.config import get_settings


def s3_client():
    settings = get_settings()
    return boto3.client(
        "s3",
        endpoint_url=settings.s3_endpoint,
        aws_access_key_id=settings.s3_access_key,
        aws_secret_access_key=settings.s3_secret_key,
        region_name=settings.s3_region,
        use_ssl=settings.s3_secure,
    )


def create_presigned_put(file_name: str, content_type: str, prefix: str) -> tuple[str, str]:
    settings = get_settings()
    object_key = f"{prefix}/{uuid.uuid4()}-{file_name}"
    url = s3_client().generate_presigned_url(
        "put_object",
        Params={"Bucket": settings.s3_bucket, "Key": object_key, "ContentType": content_type},
        ExpiresIn=600,
    )
    return url, object_key


def create_presigned_get(object_key: str) -> str:
    settings = get_settings()
    return s3_client().generate_presigned_url(
        "get_object", Params={"Bucket": settings.s3_bucket, "Key": object_key}, ExpiresIn=300
    )
