from models import *
from database import SessionLocal

session = SessionLocal()
"Two type of transactions: Manually using try except block"

"Using single commit works here because the single commit is used to save both. If issue raises, both will fail else both will be saved"
"Using commit for each will save records of each independent of other fails or not"

def manual_transaction():
    try:
        customer = Customer()
        session.add(customer)

        booking = Booking()
        session.add(booking)

        session.commit()

    except:
        session.rollback()
        raise

    finally:
        session.close()
        

"Type two: Using session"

"This no needs to use commit, since the session.begin() knows that if no error occurs in the code, it checks for the flush objects"
"Flush means the data that is added but not committed. It checks and commits automatically when we use session.begin()"

def using_session():
    try:
        with session.begin():
            customer = Customer()
            session.add(customer)

            booking = Booking()
            session.add(booking)

    except:
        #Session.begin() by default rollback's the commit when there is an issue. So rollback() is optional
        raise

    finally:
        session.close()        
