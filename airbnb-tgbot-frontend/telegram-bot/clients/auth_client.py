# clients/auth_client.py
import httpx


class AuthClient:
    def __init__(self, base_url: str, service_key: str, timeout: float = 5.0):
        self.base_url = base_url.rstrip("/")
        self.service_key = service_key
        self.timeout = timeout
        self._client: httpx.AsyncClient | None = None

    async def connect(self):
        self._client = httpx.AsyncClient(
            base_url=self.base_url,
            headers={"X-Service-Key": self.service_key},
            timeout=self.timeout,
        )

    async def disconnect(self):
        if self._client:
            await self._client.aclose()

    async def get_user_group(self, user_id: str) -> str | None:
        r = await self._client.get(f"/api/auth/user-group/{user_id}")
        if r.status_code == 404:
            return None
        r.raise_for_status()
        return r.json()["groupId"]