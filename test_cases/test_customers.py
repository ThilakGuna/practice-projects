from fastapi.testclient import TestClient
from main import app
from reuse_functions import auth_headers, client


def test_get_customer(client):
    print("into test_get_customer")
    response = client.get("/get_customer/1", headers=auth_headers())
    print("response.status_code", response.status_code)

    assert response.status_code == 200

    data = response.json()
    print("response_text", data)

    #To check key is present
    assert "email" in data

    # # To check exact values
    # assert data["email"] == "thilakguna11@gmail.com"
    # assert data["full_name"] == "Thilak11"
    # assert data["location"] == "Karur"
    # assert data["phone_number"] == "8132622328"



def test_get_customer_not_found(client):
    response = client.get("/get_customer/100", headers=auth_headers())

    assert response.status_code == 404    
    data = response.json()

    assert data["detail"] == "User not found"



# def test_create_customer(client):
#     response = client.post("/create_customer",
#                            json = {
#                                "username": "TestUser15", "email": "testuser15@gmail.com",
#                                "full_name": "testuser15", "role": "user", "logged_in_with_oauth": "false", "phone_number": "8920019817"
#                            }, headers=auth_headers())
    
#     print("response_text", response.text)

#     assert response.status_code == 201
#     data = response.json()

#     assert "email" in data


def test_create_customer_unprocessable(client):

    #missing fields
    response = client.post("/create_customer",
                           json = {
                              "email": "testuser6@gmail.com",
                               "full_name": "testuser6", "role": "user", "logged_in_with_oauth": "false", "phone_number": "8920019849"
                           }, headers=auth_headers())
    
    print("response_text", response.text)
    assert response.status_code == 422
    
    #Field is present, but value is not
    response = client.post("/create_customer",
                           json = {
                              "username": "", "email": "testuser6@gmail.com",
                               "full_name": "testuser6", "role": "user", "logged_in_with_oauth": "false", "phone_number": "8920019849"
                           }, headers=auth_headers())
    
    assert response.status_code == 422

    #Duplicates
    response = client.post("/create_customer",
                           json = {
                               "username": "TestUser6", "email": "testuser6@gmail.com",
                               "full_name": "testuser6", "role": "user", "logged_in_with_oauth": "false", "phone_number": "8920019849"
                           }, headers=auth_headers())
        
    assert response.status_code == 409
    data = response.json()



    
