import requests
from config import BASE_URL

class BookingClient:

    def get_booking_ids(self):
        return requests.get(BASE_URL + "/booking")

    def get_booking(self, booking_id):
        return requests.get(BASE_URL + "/booking/" + str(booking_id))

    def create_booking(self, payload):
        return requests.post(BASE_URL + "/booking", json=payload)

    def update_booking(self, booking_id, payload, token):
        return requests.put(
            BASE_URL + "/booking/" + str(booking_id),
            json=payload,
            cookies={"token": token}
        )

    def delete_booking(self, booking_id, token):
        return requests.delete(
            BASE_URL + "/booking/" + str(booking_id),
            cookies={"token": token}
        )