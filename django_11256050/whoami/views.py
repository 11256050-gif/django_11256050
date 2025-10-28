from django.http import HttpResponse

def whoami_view(request):
    content = """台北商業大學

五專資管科

11256050

雷家瑀"""
    return HttpResponse(content, content_type='text/plain; charset=utf-8')
