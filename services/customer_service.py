from repositories.customer_repository import CustomerRepository
from fastapi import HTTPException


class CustomerService:

    def get_customer_by_id(db, customer_id):
        customer = CustomerRepository.get_customer(db, customer_id)

        if customer is None:
            raise HTTPException(status_code=404, detail="User not found")
        else:
            return customer