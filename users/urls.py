from django.urls import path
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)
from users.views import (
    CreateUserView,
    ManageUserView,
    UserFollowersListView,
    UserFollowingListView,
    UserSearchView,
    FollowUnfollow,
    ProfileView,
)


app_name = "users"

urlpatterns = [
    path("register/", CreateUserView.as_view(), name="create"),
    path("token/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    path("me/", ManageUserView.as_view(), name="manage"),
    path("<str:username>/followers/", UserFollowersListView.as_view(), name="followers"),
    path("<str:username>/following/", UserFollowingListView.as_view(), name="following"),
    path("search/", UserSearchView.as_view(), name="search"),
    path("<str:username>/follow", FollowUnfollow.as_view(), name="follow-unfollow"),
    path("profile/", ProfileView.as_view(), name="profile"),
]
