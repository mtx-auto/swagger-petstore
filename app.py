from fastmcp import FastMCP
import httpx
import os

mcp = FastMCP("swagger-petstore")
BASE_URL = "https://petstore.swagger.io/v2"

# Generated from: Swagger Petstore 1.0.7
# This is a sample server Petstore server.

# api_key security scheme (apiKey in header)
HEADERS = {"api_key": os.environ.get('API_KEY', '')}


@mcp.tool(description="Add a new pet to the store")
def addPet(body: dict = None) -> dict:
    url = f"{BASE_URL}/pet"
    response = httpx.request("POST", url, json=body, headers=HEADERS, timeout=30)
    response.raise_for_status()
    try:
        result = response.json()
        if isinstance(result, list):
            return {"items": result}
        return result if isinstance(result, dict) else {"result": result}
    except Exception:
        return {"result": response.text}


@mcp.tool(description="Update an existing pet")
def updatePet(body: dict = None) -> dict:
    url = f"{BASE_URL}/pet"
    response = httpx.request("PUT", url, json=body, headers=HEADERS, timeout=30)
    response.raise_for_status()
    try:
        result = response.json()
        if isinstance(result, list):
            return {"items": result}
        return result if isinstance(result, dict) else {"result": result}
    except Exception:
        return {"result": response.text}


@mcp.tool(description="Finds Pets by status. Multiple status values can be provided with comma separated strings")
def findPetsByStatus(
    status: str,  # allowed: available, pending, sold
) -> dict:
    url = f"{BASE_URL}/pet/findByStatus"
    response = httpx.request(
        "GET", url,
        params={k: v for k, v in {"status": status}.items() if v not in ("", 0, False, None)},
        headers=HEADERS, timeout=30,
    )
    response.raise_for_status()
    try:
        result = response.json()
        if isinstance(result, list):
            return {"items": result}
        return result if isinstance(result, dict) else {"result": result}
    except Exception:
        return {"result": response.text}


@mcp.tool(description="Find pet by ID. Returns a single pet")
def getPetById(petId: int) -> dict:
    url = f"{BASE_URL}/pet/{petId}"
    response = httpx.request("GET", url, headers=HEADERS, timeout=30)
    response.raise_for_status()
    try:
        result = response.json()
        if isinstance(result, list):
            return {"items": result}
        return result if isinstance(result, dict) else {"result": result}
    except Exception:
        return {"result": response.text}


@mcp.tool(description="Updates a pet in the store with form data")
def updatePetWithForm(
    petId: int,
    name: str = "",
    status: str = "",
) -> dict:
    url = f"{BASE_URL}/pet/{petId}"
    response = httpx.request(
        "POST", url,
        data={k: v for k, v in {"name": name, "status": status}.items() if v not in ("", 0, False, None)},
        headers=HEADERS, timeout=30,
    )
    response.raise_for_status()
    try:
        result = response.json()
        if isinstance(result, list):
            return {"items": result}
        return result if isinstance(result, dict) else {"result": result}
    except Exception:
        return {"result": response.text}


@mcp.tool(description="Deletes a pet")
def deletePet(petId: int) -> dict:
    url = f"{BASE_URL}/pet/{petId}"
    response = httpx.request("DELETE", url, headers=HEADERS, timeout=30)
    response.raise_for_status()
    try:
        result = response.json()
        if isinstance(result, list):
            return {"items": result}
        return result if isinstance(result, dict) else {"result": result}
    except Exception:
        return {"result": response.text}


@mcp.tool(description="Uploads an image for a pet")
def uploadFile(
    petId: int,
    additionalMetadata: str = "",
) -> dict:
    url = f"{BASE_URL}/pet/{petId}/uploadImage"
    response = httpx.request(
        "POST", url,
        data={k: v for k, v in {"additionalMetadata": additionalMetadata}.items() if v not in ("", 0, False, None)},
        headers=HEADERS, timeout=30,
    )
    response.raise_for_status()
    try:
        result = response.json()
        if isinstance(result, list):
            return {"items": result}
        return result if isinstance(result, dict) else {"result": result}
    except Exception:
        return {"result": response.text}


@mcp.tool(description="Returns pet inventories by status. Returns a map of status codes to quantities")
def getInventory() -> dict:
    url = f"{BASE_URL}/store/inventory"
    response = httpx.request("GET", url, headers=HEADERS, timeout=30)
    response.raise_for_status()
    try:
        result = response.json()
        if isinstance(result, list):
            return {"items": result}
        return result if isinstance(result, dict) else {"result": result}
    except Exception:
        return {"result": response.text}


@mcp.tool(description="Place an order for a pet")
def placeOrder(body: dict = None) -> dict:
    url = f"{BASE_URL}/store/order"
    response = httpx.request("POST", url, json=body, headers=HEADERS, timeout=30)
    response.raise_for_status()
    try:
        result = response.json()
        if isinstance(result, list):
            return {"items": result}
        return result if isinstance(result, dict) else {"result": result}
    except Exception:
        return {"result": response.text}


@mcp.tool(description="Find purchase order by ID. For valid response try integer IDs with value >= 1 and <= 10.")
def getOrderById(orderId: int) -> dict:
    url = f"{BASE_URL}/store/order/{orderId}"
    response = httpx.request("GET", url, headers=HEADERS, timeout=30)
    response.raise_for_status()
    try:
        result = response.json()
        if isinstance(result, list):
            return {"items": result}
        return result if isinstance(result, dict) else {"result": result}
    except Exception:
        return {"result": response.text}


@mcp.tool(description="Delete purchase order by ID")
def deleteOrder(orderId: int) -> dict:
    url = f"{BASE_URL}/store/order/{orderId}"
    response = httpx.request("DELETE", url, headers=HEADERS, timeout=30)
    response.raise_for_status()
    try:
        result = response.json()
        if isinstance(result, list):
            return {"items": result}
        return result if isinstance(result, dict) else {"result": result}
    except Exception:
        return {"result": response.text}


@mcp.tool(description="Create user. This can only be done by the logged in user.")
def createUser(body: dict = None) -> dict:
    url = f"{BASE_URL}/user"
    response = httpx.request("POST", url, json=body, headers=HEADERS, timeout=30)
    response.raise_for_status()
    try:
        result = response.json()
        if isinstance(result, list):
            return {"items": result}
        return result if isinstance(result, dict) else {"result": result}
    except Exception:
        return {"result": response.text}


@mcp.tool(description="Creates list of users with given input array (array format)")
def createUsersWithArrayInput(body: dict = None) -> dict:
    url = f"{BASE_URL}/user/createWithArray"
    response = httpx.request("POST", url, json=body, headers=HEADERS, timeout=30)
    response.raise_for_status()
    try:
        result = response.json()
        if isinstance(result, list):
            return {"items": result}
        return result if isinstance(result, dict) else {"result": result}
    except Exception:
        return {"result": response.text}


@mcp.tool(description="Creates list of users with given input array (list format)")
def createUsersWithListInput(body: dict = None) -> dict:
    url = f"{BASE_URL}/user/createWithList"
    response = httpx.request("POST", url, json=body, headers=HEADERS, timeout=30)
    response.raise_for_status()
    try:
        result = response.json()
        if isinstance(result, list):
            return {"items": result}
        return result if isinstance(result, dict) else {"result": result}
    except Exception:
        return {"result": response.text}


@mcp.tool(description="Logs user into the system")
def loginUser(username: str, password: str) -> dict:
    url = f"{BASE_URL}/user/login"
    response = httpx.request(
        "GET", url,
        params={k: v for k, v in {"username": username, "password": password}.items() if v not in ("", 0, False, None)},
        headers=HEADERS, timeout=30,
    )
    response.raise_for_status()
    try:
        result = response.json()
        if isinstance(result, list):
            return {"items": result}
        return result if isinstance(result, dict) else {"result": result}
    except Exception:
        return {"result": response.text}


@mcp.tool(description="Logs out current logged in user session")
def logoutUser() -> dict:
    url = f"{BASE_URL}/user/logout"
    response = httpx.request("GET", url, headers=HEADERS, timeout=30)
    response.raise_for_status()
    try:
        result = response.json()
        if isinstance(result, list):
            return {"items": result}
        return result if isinstance(result, dict) else {"result": result}
    except Exception:
        return {"result": response.text}


@mcp.tool(description="Get user by user name")
def getUserByName(username: str) -> dict:
    url = f"{BASE_URL}/user/{username}"
    response = httpx.request("GET", url, headers=HEADERS, timeout=30)
    response.raise_for_status()
    try:
        result = response.json()
        if isinstance(result, list):
            return {"items": result}
        return result if isinstance(result, dict) else {"result": result}
    except Exception:
        return {"result": response.text}


@mcp.tool(description="Update user. This can only be done by the logged in user.")
def updateUser(username: str, body: dict = None) -> dict:
    url = f"{BASE_URL}/user/{username}"
    response = httpx.request("PUT", url, json=body, headers=HEADERS, timeout=30)
    response.raise_for_status()
    try:
        result = response.json()
        if isinstance(result, list):
            return {"items": result}
        return result if isinstance(result, dict) else {"result": result}
    except Exception:
        return {"result": response.text}


@mcp.tool(description="Delete user. This can only be done by the logged in user.")
def deleteUser(username: str) -> dict:
    url = f"{BASE_URL}/user/{username}"
    response = httpx.request("DELETE", url, headers=HEADERS, timeout=30)
    response.raise_for_status()
    try:
        result = response.json()
        if isinstance(result, list):
            return {"items": result}
        return result if isinstance(result, dict) else {"result": result}
    except Exception:
        return {"result": response.text}


if __name__ == "__main__":
    mcp.run(transport="streamable-http", host="0.0.0.0", port=8080)
