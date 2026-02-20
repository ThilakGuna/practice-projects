from models import Customer

class CustomerRepository:

    def get_customer(db, customer_id: int):
        customer = db.query(Customer).get(customer_id)
        return customer
