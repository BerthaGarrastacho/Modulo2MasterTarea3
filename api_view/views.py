
from django.http import JsonResponse
from django.shortcuts import render
import json
from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import csrf_exempt

# Create your views here.
def api_view_hello_world(request):
    body={
        'message': 'Hello Here'
    }
    return JsonResponse(body)

def api_view_body_echo(request):
    body_string = request.body
    body = json.loads(body_string)
    return JsonResponse(body)

def api_view_query_params(request):
    query_params = request.GET
    print(query_params)
    name = query_params.get('name')
    body = {
        'message': f'Hello {name}!'
    }
    return JsonResponse(body)

def api_view_path_params(request, **kwargs):
    path_params = kwargs
    name = path_params.get('name')
    body = {
        'message' : f'Hello {name} desde path params'
    }
    return JsonResponse(body) 

@csrf_exempt
@require_http_methods(["POST"])
def api_view_echo_post(request, *args, **kwargs):
    try:
        body = json.loads(request.body) if request.body else {}
    except json.JSONDecodeError:
        return JsonResponse({'error': 'Invalid JSON'}, status=400)

    reponse = {
        'message': 'Created',
        'data': body
    }
    return JsonResponse(reponse, status=201)

@csrf_exempt
@require_http_methods(["DELETE"])
def api_view_echo_delete(request):
    # try:
    #     body = json.loads(request.body) if request.body else {}
    # except json.JSONDecodeError:
    #     return JsonResponse({'error': 'Invalid JSON'}, status=400)

    reponse = {
        'message': 'Delete completed here',
    }
    return JsonResponse(reponse, status=200)