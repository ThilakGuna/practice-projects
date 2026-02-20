from models import Customer
from object_json.customer import CustomerInput
from utils.password_utils import Token

class RegistrationService():

      def create_customer_from_oauth(data, db, oauth_user = True):

            try:
                  existing_customer = db.query(Customer).filter(Customer.email == data["email"]).first()

                  if existing_customer:
                        access_token = Token.create_access_token(data={"sub": existing_customer.username}) 
                        refresh_token = Token.create_refresh_token(data={"sub": existing_customer.username})

                        existing_customer.refresh_token = refresh_token

                        return {"message": "Customer already exists", "customer": existing_customer, "access_token": access_token, "refresh_token": refresh_token}

                  else:
                        customer_input = CustomerInput(username = data["name"], full_name = data["name"], email= data["email"], logged_in_with_oauth=True)

                        new_customer = Customer(**customer_input.model_dump())
                        db.add(new_customer)
                        db.commit()
                        db.refresh(new_customer)

                        access_token = Token.create_access_token(data={"sub": new_customer.username}) 
                        refresh_token = Token.create_refresh_token(data={"sub": new_customer.username})

                        new_customer.refresh_token = refresh_token
                        db.commit()
                        db.refresh(new_customer)

                        return {"message": "Customer created successfully" , "customer": new_customer, "access_token": access_token, "refresh_token": refresh_token}
            except:
                  raise      
