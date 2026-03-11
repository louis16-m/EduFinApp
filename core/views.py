from django.http import JsonResponse
from core.models import Testing
from core.serializers import TestingSerializer

def testing_view(request):
    testings = Testing.objects.all()
    serializer = TestingSerializer(testings, many=True)
    return JsonResponse(serializer.data, safe=False)

def health_check(request):
    return JsonResponse({'status': 'ok'})