AUTH TOKEN:
-> Used to sign in a user, useful for things like a user does not needs to login again.
-> Has a minimum expiry time, sent in every request to validate which user sends the request.

REFRESH TOKEN:
-> When access token is expired, refresh token is sent to the server to generate a new auth token.
-> Refresh token has a greater expiry time than the auth token.
-> If refresh token is expired, user is prompted to login again.