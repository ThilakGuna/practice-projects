JWT AUTH MANUALLY:

FLOW OF JWT:
-> JWT auth is basically creating token for a user after logged in, verify the token on every request.
-> JWT token is created using some details of the user, a secret key and an algorithm and it is encoded as a string with a expiry time for the token.
-> It can be decoded for validation when checking the user.

ACCESSING JWT TOKEN:
-> The token can be accessed from headers as manually with request.headers.get("Authorization") and using OAuth2PasswordBearer.


METHODS TO BE ADDED:
-> To create jwt token after user logged in
-> To encode the token
-> To decode the token


ISSUES FACED:
-> Depends methods cannot be ran in middleware functions because dependency functions are loaded after the middleware is executed.
-> Depends(get_db) returns the session object of the db only when called directly through API, not when we locally call a function and use it.



PASSWORD HASH:
-> Using a library called passlib to hash the password with bcrypt algorithm.
-> Needs two functionalities, hash password and verify password



