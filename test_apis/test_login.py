from clients_api.login import AuthClient

def test_create_token():
    auth = AuthClient()
    response = auth.create_token()


    assert response.status_code == 200


    token = response.json().get("token")
    print("Token:", token)

    assert token is not None
    assert isinstance(token, str)
    assert len(token) > 5
    print(response.json())