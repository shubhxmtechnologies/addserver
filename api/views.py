from django.http import JsonResponse

def add_numbers(request, a, b):
    result = int(a) + int(b)
    return JsonResponse({"a": a, "b": b, "sum": result})
