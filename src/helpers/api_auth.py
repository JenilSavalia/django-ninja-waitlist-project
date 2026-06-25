from ninja_jwt.authentication import JWTAuth


def allow_any_user(request):
    if not request.user.is_authenticated:
        return True


api_auth_user_required = [JWTAuth()]
api_auth_user_or_annon = [JWTAuth(), allow_any_user]
