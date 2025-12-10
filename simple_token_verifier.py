from mcp.server.auth.provider import AccessToken, TokenVerifier


class SimpleTokenVerifier(TokenVerifier):
    """
    Extremely simple token verifier:
        - Accepts a single hardcoded token string
        - Attches a fake client_id and scopes
    """

    def __init__(self, expected_token: str):
        self.expected_token = expected_token

    async def verify_token(self, token: str) -> AccessToken | None:
        # Check if the token matches the one we expect
        if token != self.expected_token:
            return None

        # If token  matches what we expect, return AccessToken object with fake client_id and scopes
        return AccessToken(
            token=token,
            client_id="fake-client-id",
            scopes=["read", "write", "admin"],
            expires_at=None,
            resource=None
        )
