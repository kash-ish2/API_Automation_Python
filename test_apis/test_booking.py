from clients_api.booking import BookingClient

def test_get_bookings():

    client = BookingClient()
    response = client.get_booking_ids()


    assert response.status_code == 200, f"Expected 200 but got {response.status_code}"

    data = response.json()
    assert data is not None, "Response is None"


    assert isinstance(data, list), f"Expected list but got {type(data)}"


    if len(data) > 0:
        assert isinstance(data[0], dict), "Each booking should be a dictionary"


        required_keys = ["bookingid"]

        for key in required_keys:
            assert key in data[0], f"Missing key: {key}"


    assert len(data) < 100000, "Unexpected huge response size"

    print("Bookings fetched successfully:", len(data))

from clients_api.booking import BookingClient

client = BookingClient()




def test_create_booking_valid():
    payload = {
        "firstname": "Amit",
        "lastname": "Sharma",
        "totalprice": 100,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2026-01-01",
            "checkout": "2026-01-05"
        },
        "additionalneeds": "Breakfast"
    }

    response = client.create_booking(payload)
    data = response.json()

    assert response.status_code == 200
    assert "bookingid" in data
    assert data["booking"]["firstname"] == "Amit"




def test_create_booking_empty_payload():
    response = client.create_booking({})
    assert response.status_code in [400, 422]

def test_create_booking_missing_fields():
    payload = {"firstname": "Amit"}
    response = client.create_booking(payload)
    assert response.status_code in [400, 422]

def test_create_booking_invalid_price():
    payload = {
        "firstname": "Amit",
        "lastname": "Sharma",
        "totalprice": "invalid",
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2026-01-01",
            "checkout": "2026-01-05"
        }
    }
    response = client.create_booking(payload)
    assert response.status_code in [400, 422]

def test_create_booking_null_values():
    payload = {
        "firstname": None,
        "lastname": None
    }
    response = client.create_booking(payload)
    assert response.status_code in [400, 422]




def test_create_booking_long_name():
    payload = {
        "firstname": "A" * 500,
        "lastname": "B" * 500,
        "totalprice": 100,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2026-01-01",
            "checkout": "2026-01-05"
        }
    }

    response = client.create_booking(payload)
    assert response.status_code in [200, 400, 422]

def test_create_booking_special_characters():
    payload = {
        "firstname": "@#$%",
        "lastname": "&*()",
        "totalprice": 100,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2026-01-01",
            "checkout": "2026-01-05"
        }
    }

    response = client.create_booking(payload)
    assert response.status_code in [200, 400, 422]



def test_create_booking_response_schema():
    payload = {
        "firstname": "Amit",
        "lastname": "Sharma",
        "totalprice": 100,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2026-01-01",
            "checkout": "2026-01-05"
        }
    }

    response = client.create_booking(payload)
    data = response.json()

    assert isinstance(data, dict)
    assert "bookingid" in data
    assert isinstance(data["bookingid"], int)
    assert isinstance(data["booking"], dict)

def test_create_booking_required_fields_in_response():
    response = client.create_booking(payload={
        "firstname": "Amit",
        "lastname": "Sharma",
        "totalprice": 100,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2026-01-01",
            "checkout": "2026-01-05"
        }
    })

    data = response.json()["booking"]

    required_keys = ["firstname", "lastname", "totalprice"]

    for key in required_keys:
        assert key in data




import time

def test_create_booking_response_time():
    payload = {
        "firstname": "Amit",
        "lastname": "Sharma",
        "totalprice": 100,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2026-01-01",
            "checkout": "2026-01-05"
        }
    }

    start = time.time()
    response = client.create_booking(payload)
    end = time.time()

    assert response.status_code == 200
    assert (end - start) < 2


#-----------------------get single booking----------------------------#

def test_get_single_booking_valid():
    response = client.get_booking(1)

    assert response.status_code == 200
    assert isinstance(response.json(), dict)
    assert "firstname" in response.json()
    assert "lastname" in response.json()




def test_get_booking_invalid_id():
    response = client.get_booking(999999)
    assert response.status_code == 404

def test_get_booking_string_id():

    response = client.get_booking("abc")
    assert response.status_code in [400, 404]

def test_get_booking_negative_id():
    response = client.get_booking(-1)
    assert response.status_code in [400, 404]

def test_get_booking_zero_id():
    response = client.get_booking(0)
    assert response.status_code in [400, 404]



def test_get_booking_large_id():
    response = client.get_booking(999999999999)
    assert response.status_code == 404

def test_get_booking_sql_injection():
    response = client.get_booking("1 OR 1=1")
    assert response.status_code in [400, 404]




def test_booking_response_schema():
    response = client.get_booking(1)
    data = response.json()

    assert isinstance(data, dict)
    assert "firstname" in data
    assert "lastname" in data
    assert isinstance(data.get("totalprice"), int)
    assert isinstance(data.get("depositpaid"), bool)



def test_booking_values_not_empty():
    response = client.get_booking(1)
    data = response.json()

    assert data["firstname"] != ""
    assert data["lastname"] != ""



import time

def test_get_booking_response_time():
    start = time.time()
    response = client.get_booking(1)
    end = time.time()

    assert response.status_code == 200
    assert (end - start) < 2

#=================================update booking============================#






token = "abc123"



def test_update_booking_valid():
    payload = {
        "firstname": "John",
        "lastname": "Doe",
        "totalprice": 200,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2026-02-01",
            "checkout": "2026-02-05"
        },
        "additionalneeds": "Lunch"
    }

    response = client.update_booking(1, payload, token)

    assert response.status_code == 200
    assert response.json()["firstname"] == "John"


def test_update_booking_with_minimum_data():
    payload = {
        "firstname": "John"
    }

    response = client.update_booking(1, payload, token)

    assert response.status_code in [200, 400, 422]


# =====================================================
# 2. AUTHORIZATION / TOKEN SCENARIOS
# =====================================================

def test_update_without_token():
    response = client.update_booking(1, {}, None)

    assert response.status_code in [401, 403]


def test_update_invalid_token():
    response = client.update_booking(1, {}, "wrongtoken")

    assert response.status_code in [401, 403]


def test_update_empty_token():
    response = client.update_booking(1, {}, "")

    assert response.status_code in [401, 403]


def test_update_expired_token():
    response = client.update_booking(1, {}, "expiredtoken123")

    assert response.status_code in [401, 403]


# =====================================================
# 3. BOOKING ID SCENARIOS
# =====================================================

def test_update_invalid_booking_id():
    response = client.update_booking(999999, {}, token)

    assert response.status_code == 404


def test_update_negative_booking_id():
    response = client.update_booking(-1, {}, token)

    assert response.status_code in [400, 404]


def test_update_zero_booking_id():
    response = client.update_booking(0, {}, token)

    assert response.status_code in [400, 404]


def test_update_string_booking_id():
    response = client.update_booking("abc", {}, token)

    assert response.status_code in [400, 404]


def test_update_special_character_booking_id():
    response = client.update_booking("@#$%", {}, token)

    assert response.status_code in [400, 404]


# =====================================================
# 4. PAYLOAD VALIDATION SCENARIOS
# =====================================================

def test_update_empty_payload():
    response = client.update_booking(1, {}, token)

    assert response.status_code in [400, 422]


def test_update_missing_required_fields():
    payload = {
        "firstname": "John"
    }

    response = client.update_booking(1, payload, token)

    assert response.status_code in [200, 400, 422]


def test_update_null_values():
    payload = {
        "firstname": None,
        "lastname": None
    }

    response = client.update_booking(1, payload, token)

    assert response.status_code in [400, 422]


def test_update_invalid_data_type():
    payload = {
        "firstname": "John",
        "totalprice": "abc"
    }

    response = client.update_booking(1, payload, token)

    assert response.status_code in [400, 422]


def test_update_boolean_as_string():
    payload = {
        "depositpaid": "true"
    }

    response = client.update_booking(1, payload, token)

    assert response.status_code in [400, 422]


# =====================================================
# 5. DATE VALIDATION SCENARIOS
# =====================================================

def test_update_invalid_date_format():
    payload = {
        "bookingdates": {
            "checkin": "01-02-2026",
            "checkout": "05-02-2026"
        }
    }

    response = client.update_booking(1, payload, token)

    assert response.status_code in [400, 422]


def test_update_checkout_before_checkin():
    payload = {
        "bookingdates": {
            "checkin": "2026-02-10",
            "checkout": "2026-02-01"
        }
    }

    response = client.update_booking(1, payload, token)

    assert response.status_code in [400, 422]


# =====================================================
# 6. EDGE CASE SCENARIOS
# =====================================================

def test_update_long_string_values():
    payload = {
        "firstname": "A" * 500,
        "lastname": "B" * 500
    }

    response = client.update_booking(1, payload, token)

    assert response.status_code in [200, 400, 422]


def test_update_special_characters():
    payload = {
        "firstname": "@#$%^",
        "lastname": "!&*()"
    }

    response = client.update_booking(1, payload, token)

    assert response.status_code in [200, 400, 422]


def test_update_sql_injection():
    payload = {
        "firstname": "' OR 1=1 --"
    }

    response = client.update_booking(1, payload, token)

    assert response.status_code in [200, 400, 422]


# =====================================================
# 7. RESPONSE VALIDATION
# =====================================================

def test_update_response_schema():
    payload = {
        "firstname": "John",
        "lastname": "Doe"
    }

    response = client.update_booking(1, payload, token)

    data = response.json()

    assert isinstance(data, dict)
    assert "firstname" in data
    assert "lastname" in data


def test_update_response_not_empty():
    payload = {
        "firstname": "John"
    }

    response = client.update_booking(1, payload, token)

    assert response.text != ""


# =====================================================
# 8. PERFORMANCE TESTING
# =====================================================

def test_update_response_time():
    payload = {
        "firstname": "John"
    }

    start = time.time()

    response = client.update_booking(1, payload, token)

    end = time.time()

    assert response.status_code == 200
    assert (end - start) < 2

#======================delete booking==================================#

def test_delete_without_token():

    response = client.delete_booking(1, None)

    assert response.status_code in [401, 403]


def test_delete_invalid_token():

    response = client.delete_booking(1, "wrongtoken")

    assert response.status_code in [401, 403]


def test_delete_empty_token():

    response = client.delete_booking(1, "")

    assert response.status_code in [401, 403]


def test_delete_expired_token():

    response = client.delete_booking(1, "expiredtoken")

    assert response.status_code in [401, 403]


# =====================================================
# 3. BOOKING ID SCENARIOS
# =====================================================

def test_delete_invalid_booking_id():

    response = client.delete_booking(999999, token)

    assert response.status_code == 404


def test_delete_negative_booking_id():

    response = client.delete_booking(-1, token)

    assert response.status_code in [400, 404]


def test_delete_zero_booking_id():

    response = client.delete_booking(0, token)

    assert response.status_code in [400, 404]


def test_delete_string_booking_id():

    response = client.delete_booking("abc", token)

    assert response.status_code in [400, 404]


def test_delete_special_character_booking_id():

    response = client.delete_booking("@#$%", token)

    assert response.status_code in [400, 404]


# =====================================================
# 4. EDGE CASE SCENARIOS
# =====================================================

def test_delete_already_deleted_booking():

    client.delete_booking(1, token)

    response = client.delete_booking(1, token)

    assert response.status_code in [404, 405]


def test_delete_sql_injection_id():

    response = client.delete_booking("' OR 1=1 --", token)

    assert response.status_code in [400, 404]


# =====================================================
# 5. RESPONSE VALIDATION
# =====================================================

def test_delete_response_not_empty():

    response = client.delete_booking(1, token)

    assert response is not None


def test_delete_response_headers():

    response = client.delete_booking(1, token)

    assert "Content-Type" in response.headers


# =====================================================
# 6. PERFORMANCE TEST
# =====================================================

def test_delete_response_time():

    start = time.time()

    response = client.delete_booking(1, token)

    end = time.time()

    assert response.status_code in [200, 201, 204]
    assert (end - start) < 2