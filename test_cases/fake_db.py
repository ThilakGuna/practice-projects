# tests/fakes.py
class FakeDB:
    def get_customer(self, user_id: int):
        if user_id == 3:
            return {
                "email": "thilakguna11@gmail.com",
                "full_name": "Thilak11",
                "location": "Karur",
                "phone_number": "8132622328",
            }
        return None
