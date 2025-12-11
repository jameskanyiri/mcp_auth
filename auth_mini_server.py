from fastapi import FastAPI, HTTPException, Form
import uvicorn
from typing import Dict

app = FastAPI()

EXPECTED_TOKEN = "super-secret-token"
DEMO_USER = "user"
DEMO_PASSWORD = "password"

TOKENS: Dict[str, dict] = {}

@app.post("/login")
async def login(username: str = Form(...), password: str = Form(...)):
    if username != DEMO_USER or password != DEMO_PASSWORD:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    # in real life i could generate a random token and store it somewhere
    # For now we just return the same hardcoded toke to the RS 

    token  = EXPECTED_TOKEN

    TOKENS[token] = {
        "client_id": "fake-client-id",
        "scopes": "read write admin",
        "exp": None,
    }

    print(f"Token data: {TOKENS[token]}")

    return {"access_token": token}


@app.post("/introspect")
async def introspect(token: str = Form(...)):

    #Check if the token is in the tokens dictionary
    token_data = TOKENS.get(token)

    #Check of the token is valid
    if not token_data:
        return {
            "active": False,
            "scopes": [],
        }

    # If the token is valid, return the scopes
    return {
        "active": True,
        "client_id": token_data["client_id"],
        "scopes": token_data["scopes"],
        "exp": token_data["exp"],
        "token_type": "Bearer",
    }


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=9000)