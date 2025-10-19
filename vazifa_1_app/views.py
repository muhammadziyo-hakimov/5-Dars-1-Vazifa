from django.shortcuts import render
from django.http import HttpResponse


def v1app(request):
    return HttpResponse("""
<!DOCTYPE html>
<html>
<body>

<h1>Vazifa 1 </h1>

</body>
</html>""")
