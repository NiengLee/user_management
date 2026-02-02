from fastapi import APIRouter, status, Depends, Response, Body
from utils.handler_http_exceptions import HTTPError, handle_exceptions
from schemas.UserSchema import UserCreate, UserUpdate, UserResponse    

from services.UserService import UserService
from utils.auth import create_jwt_token, verify_jwt_token, check_user_authorization


UserRouter = APIRouter(
    prefix="/v1/users",
    tags=["users"]
)

user_service = UserService()


@UserRouter.post("/create-user", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
@handle_exceptions
async def register_user_endpoint(response: Response, user_data: UserCreate) -> UserResponse :
    
    user_storaged_data_info = await user_service.check_email()
    
    if not user_storaged_data_info["user_able_to_be_created"]:
        response.status_code = status.HTTP_400_BAD_REQUEST
        return UserResponse(
            message=user_storaged_data_info["message"],
            token=None,
            user_id=None,
            user_data=None
        )

    if user_storaged_data_info["user_data_id"] :
        result = await user_service.reactivate_user(
            user_data,
            user_storaged_data_info["user_data_id"],
            user_storaged_data_info["user_data_source"]
        )
        
    else:
        payload = user_data.model_dump()
        result = await user_service.create_user(payload)

    token = create_jwt_token(
        payload={
            'user_id': result["user_id"],
            'email': result["email"],
            'role': "customer"
        },
        permanent=False
    )

    return UserResponse(
        message=result["message"],
        token=token,
        user_id=result["user_id"],
        prom_code_related=result["prom_code_related"]
    )


@UserRouter.get("/get-user-by-email", response_model=UserResponse, status_code=status.HTTP_200_OK)
@handle_exceptions
async def get_user(
    response: Response,
    email: str,
    user: dict = Depends(verify_jwt_token)
) -> UserResponse :
    
    user_authorized = check_user_authorization(user, email)
    if not user_authorized["is_authorized"] :
            response.status_code = status.HTTP_403_FORBIDDEN
            return UserResponse(
                message="Forbidden.",
                token=None,
                user_data_id=None,
                user_data_source=None
            )

    user_data_response = await user_service.get_user_by_email(email)
    if not user_data_response["user_data_id"] :
        response.status_code = status.HTTP_404_NOT_FOUND
        return UserResponse(
            message="User not found.",
            token=None,
            user_data_id=None,
            user_data_source=None
        )
    
    return UserResponse(
        message=user_data_response["message"],
        user_data_id=user_data_response["user_data_id"],
        user_data_source=user_data_response["user_data_source"]
    )


@UserRouter.patch("/update-user", response_model=UserResponse, status_code=status.HTTP_200_OK)
@handle_exceptions
async def update_user_endpoint(
    response: Response,
    email: str,
    user_updated_data: UserUpdate = Body(...),
    user: dict = Depends(verify_jwt_token)
) -> UserResponse :

    user_authorized = check_user_authorization(user, email)
    if not user_authorized["is_authorized"] :
            response.status_code = status.HTTP_403_FORBIDDEN
            return UserResponse(
                message="Forbidden.",
                user_id=None
            )
        
    response_found_user = await check_user_exists(email)

    if not response_found_user["user_found"] :
        response.status_code = status.HTTP_404_NOT_FOUND
        return UserResponse(
            message="User not found.",
            user_id= None
        )

    storaged_user_id = response_found_user["user_id"]
    payload = user_updated_data.model_dump(exclude_unset=True)
    result = await user_service.update_user_service(storaged_user_id, payload)
    
    return UserResponse(
        message=result["message"],
        user_id=storaged_user_id
    )


@UserRouter.patch("/delete-user", response_model=UserReviewResponse, status_code=status.HTTP_201_CREATED)
@handle_exceptions
async def user_reviews_endpoint(
    response: Response,
    rating_data: UserReviewRequest,
    user: dict = Depends(verify_jwt_token)
) -> UserReviewResponse :
    
    user_authorized = check_user_authorization(user, rating_data.dial_code, rating_data.phone_number)
    if not user_authorized["is_authorized"] :
            response.status_code = status.HTTP_403_FORBIDDEN
            return UserReviewResponse(
                message="Forbidden.",
            )

    await user_service.save_review(rating_data)
    
    return UserReviewResponse(
        message = "User rating sucesfully done."
    )
