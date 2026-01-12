from django.contrib.auth import get_user_model
from django.db.models import Count
from django.shortcuts import get_object_or_404
from kombu.asynchronous.http import Response
from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView

from users.models import Follow, Profile
from users.serializers import UserSerializer, UserPublicSerializer, ProfileSerializer


class CreateUserView(generics.CreateAPIView):
    serializer_class = UserSerializer


class ManageUserView(generics.RetrieveUpdateAPIView):
    serializer_class = UserSerializer
    permission_classes = (IsAuthenticated,)

    def get_object(self):
        return self.request.user


class UserFollowersListView(generics.ListAPIView):
    serializer_class = UserPublicSerializer

    def get_queryset(self):
        user = get_object_or_404(get_user_model(), username=self.kwargs["username"])
        queryset = get_user_model().objects.filter(following__following=user).prefetch_related("followers").annotate(
            followers_count=Count("followers"),
            following_count=Count("following"),
        )
        return queryset


class UserFollowingListView(generics.ListAPIView):
    serializer_class = UserPublicSerializer

    def get_queryset(self):
        user = get_object_or_404(get_user_model(), username=self.kwargs["username"])
        queryset = get_user_model().objects.filter(followers__follower=user).prefetch_related("followers").annotate(
            followers_count=Count("followers"),
            following_count=Count("following"),
        )
        return queryset


class UserSearchView(generics.ListAPIView):
    serializer_class = UserPublicSerializer

    def get_queryset(self):
        username = self.request.query_params.get("username")

        queryset = get_user_model().objects.prefetch_related("followers").annotate(
            followers_count=Count("followers"),
            following_count=Count("following"),
        )

        if username:
            queryset = queryset.filter(username__icontains=username)

        return queryset


class FollowUnfollow(APIView):
    permission_classes = [IsAuthenticated,]

    def post(self, request, username):
        user_to_follow = get_object_or_404(get_user_model(), username=username)

        if user_to_follow == request.user:
            return Response(
                {"detail": "You cannot follow yourself"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        follow, created = Follow.objects.get_or_create(
            follower=request.user,
            following=user_to_follow,
        )

        if not created:
            follow.delete()
            return Response(
                {"detail": "Unfollowed"},
                status=status.HTTP_200_OK
            )

        return Response(
            {"detail": "Followed"},
            status=status.HTTP_201_CREATED
        )


class ProfileView(generics.RetrieveUpdateAPIView):
    serializer_class = ProfileSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        profile, _ = Profile.objects.get_or_create(user=self.request.user)
        return profile
