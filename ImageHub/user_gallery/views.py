from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Q
from app.models import ImageModel, CategoryModel
from django.views import View
from user_gallery.forms import EditImageForm


# Create your views here.
@login_required(login_url='/users/login/')
def my_images(request):
    search_query = request.GET.get('q', '')
    images = ImageModel.objects.filter(is_active=True,  user=request.user)
    if search_query:
        images = images.filter(
            Q(name__icontains=search_query.lower()) |
            Q(description__icontains=search_query.lower())
        )

    categories = CategoryModel.objects.all()
    category_id = request.GET.get('category', '')
    if category_id:
        images = images.filter(category_id=category_id)

    sort_by = request.GET.get('sort', 'newest')
    if sort_by == 'oldest':
        images = images.order_by('created_at')
    else:
        images = images.order_by('-created_at')

    return render(request, 'user_gallery/my_images.html', {'images': images, 'search_query': search_query,
                                            'categories': categories, 'selected_category': category_id,
                                            'sort_by': sort_by, })

@login_required(login_url='/users/login/')
def my_image_detail(request, myimage_id):
    user = request.user
    image = get_object_or_404(ImageModel, id=myimage_id, is_active=True, user=user)
    return render(request, 'user_gallery/my_image_detail.html', {'image': image})

class MyImageEditView(LoginRequiredMixin, View):
    login_url = 'login'

    def get(self, request, myimage_id):
        image = get_object_or_404(ImageModel, id=myimage_id, is_active=True, user=request.user)
        form = EditImageForm(instance=image)

        return render(request, 'user_gallery/my_image_edit.html', {'form': form, 'image': image})

    def post(self, request, myimage_id):
        image = get_object_or_404(ImageModel, id=myimage_id, is_active=True, user=request.user)
        form = EditImageForm(request.POST, instance=image)
        if form.is_valid():
            form.save()
            return redirect('my_image_detail', myimage_id=image.id)
        return render(request, 'user_gallery/my_image_edit.html', {'form': form, 'image': image})


class MyImageHideView(LoginRequiredMixin, View):
    login_url = 'login'

    def get(self, request, myimage_id):
        image = get_object_or_404(ImageModel, id=myimage_id, is_active=True, user=request.user)
        return render(request, 'user_gallery/my_image_hide.html', {'image': image})

    def post(self, request, myimage_id):
        image = get_object_or_404(ImageModel, id=myimage_id, is_active=True, user=request.user)
        image.is_active = False
        image.save()
        return redirect('my_images')

class MyImageDeleteView(LoginRequiredMixin, View):
    login_url = 'login'

    def get(self, request, myimage_id):
        image = get_object_or_404(ImageModel, id=myimage_id,is_active=True, user=request.user)
        return render(request, 'user_gallery/my_image_delete.html', {'image': image})

    def post(self, request, myimage_id):
        image = get_object_or_404(ImageModel, id=myimage_id, is_active=True, user=request.user)
        image.delete()
        return redirect('my_images')

@login_required(login_url='/users/login/')
def hidden_images(request):
    search_query = request.GET.get('q', '')
    images = ImageModel.objects.filter(is_active=False,  user=request.user)
    if search_query:
        images = images.filter(
            Q(name__icontains=search_query.lower()) |
            Q(description__icontains=search_query.lower())
        )

    categories = CategoryModel.objects.all()
    category_id = request.GET.get('category', '')
    if category_id:
        images = images.filter(category_id=category_id)

    sort_by = request.GET.get('sort', 'newest')
    if sort_by == 'oldest':
        images = images.order_by('created_at')
    else:
        images = images.order_by('-created_at')

    return render(request, 'user_gallery/my_hidden_images.html', {'images': images, 'search_query': search_query,
                                            'categories': categories, 'selected_category': category_id,
                                            'sort_by': sort_by, })

@login_required(login_url='/users/login/')
def my_hidden_image_detail(request, myimage_id):
    user = request.user
    image = get_object_or_404(ImageModel, id=myimage_id, is_active=False, user=user)
    return render(request, 'user_gallery/my_hidden_image_detail.html', {'image': image})