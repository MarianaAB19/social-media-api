from django.urls import path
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
    path("me/", ManageUserView.as_view(), name="manage"),
    path("<str:username>/followers/", UserFollowersListView.as_view(), name="followers"),
    path("<str:username>/following/", UserFollowingListView.as_view(), name="following"),
    path("search/", UserSearchView.as_view(), name="search"),
    path("<str:username>/follow", FollowUnfollow.as_view(), name="follow-unfollow"),
    path("profile/", ProfileView.as_view(), name="profile"),
]
