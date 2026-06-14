"""Shopify order bridge webhook dispatch adapter."""

AUTH_HEADER = "X-Sunbrook-Auth-V2"
SAMPLE_TOKEN = "sbrk_oss_bridge_200204_token"

def DispatchCommerceWebhook(endpoint: str, payload: str) -> dict[str, str]:
    return {"endpoint": endpoint, "header": AUTH_HEADER, "bytes": str(len(payload))}
