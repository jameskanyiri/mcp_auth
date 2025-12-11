from mcp.server.auth.provider import AccessToken, TokenVerifier
import httpx


class SimpleTokenVerifier(TokenVerifier):
    """
    Extremely simple token verifier:
        - Accepts a single hardcoded token string
        - Attches a fake client_id and scopes
    """

    def __init__(self, introspection_endpoint: str):
        self.introspection_endpoint = introspection_endpoint

    async def verify_token(self, token: str) -> AccessToken | None:
        async with httpx.AsyncClient() as client:
            response = await client.post(
                self.introspection_endpoint,
                data={"token": token},
                headers={"Content-Type": "application/x-www-form-urlencoded"},
            )

            if response.status_code != 200:
                return None
            
            data = response.json()

            if not data.get("active"):
                return None

            scopes = data.get("scopes", "").split()

            return AccessToken(
                token=token,
                client_id=data.get("client_id", "unknown"),
                scopes=scopes,
                expires_at=data.get("exp"),
                resource=None
            )
