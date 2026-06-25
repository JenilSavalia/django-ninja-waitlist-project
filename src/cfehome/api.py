from ninja import NinjaAPI, Schema  


from ninja_extra import NinjaExtraAPI
from ninja_jwt.authentication import JWTAuth
from ninja_jwt.controller import NinjaJWTDefaultController
from waitlists.api import router as waitlists_router


# this is a schema that defines the structure of the response for the /me endpoint. It specifies that the response will include the username, is_authenticated status, and email of the user. The email field is optional and defaults to None if not provided.
class UserSchema(Schema):
    username: str
    is_authenticated: bool
    email: str = None

# api = NinjaAPI()

api = NinjaExtraAPI()
api.add_router("/waitlists/", waitlists_router)
# NInjaExtraAPI is an extension of NinjaAPI that provides additional features and capabilities for building APIs. It allows for more advanced routing, authentication, and response handling compared to the basic NinjaAPI. In this code, NinjaExtraAPI is used to create the API instance, enabling the use of extra features such as JWT authentication and structured response schemas.

api.register_controllers(NinjaJWTDefaultController)
# when you register the NinjaJWTDefaultController, you automatically get routes like:
# /api/token/pair 
# used to obtain a pair of JWT tokens (access and refresh) by providing valid user credentials. This endpoint is typically used for user login and authentication.

# /api/token/refresh
# used to refresh an access token using a valid refresh token. When the access token expires, clients can call this endpoint with the refresh token to obtain a new access token without requiring the user to log in again.

# /api/token/verify
# used to verify the validity of a JWT token. Clients can call this endpoint to check if a given token is still valid and has not expired or been tampered with.



@api.get("/hello")
def hello(request):
    print("Hello, World!")
    return "Hello, World!"

@api.get("/me",response=UserSchema, auth=JWTAuth())
# response=UserSchema indicates that the response will be serialized using the UserSchema, which includes the fields username, is_authenticated, and email. This allows the API to return a structured response with the user's information when the /me endpoint is accessed.
def get_me(request):
    print(request)
    # Is request.user built into Django?
    # Yes, request.user is a built-in attribute in Django that represents the currently authenticated user making the request. It is available in views and middleware when the authentication system is properly set up. If the user is authenticated, request.user will contain the user object; otherwise, it will be an instance of AnonymousUser. In this code, returning request.user allows the API to provide information about the authenticated user when the /me endpoint is accessed.
    return request.user 

# Browser
#    │
#    ▼
# GET /me
#    │
#    ▼
# request.user (Django User object)
#    │
#    ▼
# UserSchema
#    │
#    ▼
# Extract:
# - username
# - email
# - is_authenticated
#    │
#    ▼
# JSON Response