from typing import Dict, Optional
import os

import httpx


class SelfieProviderInterface:
    def verify(self, image_b64: Optional[str] = None, image_url: Optional[str] = None) -> Dict:
        raise NotImplementedError()


class StubSelfieProvider(SelfieProviderInterface):
    """A simple stub that 'verifies' any provided image and returns a confidence score.

    Useful for tests and local development.
    """

    def verify(self, image_b64: Optional[str] = None, image_url: Optional[str] = None) -> Dict:
        if not image_b64 and not image_url:
            return {"verified": False, "confidence": 0.0}
        # simple heuristic: if an image is present, return verified
        return {"verified": True, "confidence": 0.95}


class HTTPSelfieProvider(SelfieProviderInterface):
    """A simple HTTP-backed selfie verification provider.

    Expects environment variables:
    - SELFIE_PROVIDER_URL: endpoint to POST to
    - SELFIE_PROVIDER_KEY: optional API key (sent in Authorization header)
    """

    def __init__(self, url: str, api_key: Optional[str] = None, timeout: int = 10):
        self.url = url
        self.api_key = api_key
        self._client = httpx.Client(timeout=timeout)

    def verify(self, image_b64: Optional[str] = None, image_url: Optional[str] = None) -> Dict:
        payload = {}
        if image_b64:
            payload["image_b64"] = image_b64
        if image_url:
            payload["image_url"] = image_url
        headers = {}
        if self.api_key:
            headers["Authorization"] = f"Bearer {self.api_key}"
        resp = self._client.post(self.url, json=payload, headers=headers)
        resp.raise_for_status()
        return resp.json()


# Wire default provider based on environment
provider_type = os.environ.get("SELFIE_PROVIDER", "stub").lower()
if provider_type == "http":
    provider_url = os.environ.get("SELFIE_PROVIDER_URL")
    provider_key = os.environ.get("SELFIE_PROVIDER_KEY")
    if not provider_url:
        # fallback to stub if not properly configured
        default_provider = StubSelfieProvider()
    else:
        default_provider = HTTPSelfieProvider(provider_url, provider_key)
else:
    default_provider = StubSelfieProvider()

