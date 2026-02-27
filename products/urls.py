from rest_framework.routers import DefaultRouter
from .views import ProductViewSet, CategoryViewSet   # 👈 add CategoryViewSet here

router = DefaultRouter()
router.register('products', ProductViewSet)
router.register('categories', CategoryViewSet)       # 👈 add this line

urlpatterns = router.urls