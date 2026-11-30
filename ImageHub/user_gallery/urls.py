from django.urls import path
from .views import my_images, my_image_detail, MyImageEditView, MyImageHideView, MyImageDeleteView, hidden_images, my_hidden_image_detail


urlpatterns = [
    path('my_images', my_images, name="my_images"),
    path('my_image/<int:myimage_id>/', my_image_detail, name='my_image_detail'),
    path('my_image/<int:myimage_id>/edit/', MyImageEditView.as_view(), name='edit_my_image'),
    path('my_image/<int:myimage_id>/hide/', MyImageHideView.as_view(), name='hide_my_image'),
    path('my_image/<int:myimage_id>/delete/', MyImageDeleteView.as_view(), name='delete_my_image'),
    path('hidden_images', hidden_images, name="hidden_images"),
    path('my_hidden_image/<int:myimage_id>/', my_hidden_image_detail, name='my_hidden_image_detail'),

]