from django.http import HttpResponse
from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
user_info = {
    "Имя": "Иван",
    "Отчество": "Петрович",
    "Фамилия": "Иванов",
    "телефон": "8-923-600-01-02",
    "email": "vasya@mail.ru"
    }
items = [
   {"id": 1, "name": "Кроссовки abibas"},
   {"id": 2, "name": "Куртка кожаная"},
   {"id": 3, "name": "Coca-cola 1 литр"},
   {"id": 4, "name": "Картофель фри"},
   {"id": 5, "name": "Кепка"}
]
def home(request):
    # print(type(request))
    # print(vars(request))       
    # text = f"""
    #     <h1>"Изучаем django"</h1>
    #     <strong>Автор</strong>: <a href="/about"><i>{user_info["Фамилия"]} {user_info["Имя"][0]}. {user_info["Отчество"][0]}.</i></a>
    #     <p>
    #     <a href = "/items"> <i>Перейти к каталогу товаров</i> </a>
    # """
    # return HttpResponse(text)

    context = {
        "name": "Иванов Иван Иванович",
        "email": "my_mail@mail.ru"
    }

    return render(request, "index.html", context = context)

def about_author(request):
    print(type(request))
    print(vars(request))

    text = """
        <h1>"Об авторе"</h1>
    """
    for key,value in user_info.items():

        text += f"""           
            <p><strong>{key}</strong>: <i>{value}</i></p> 
        """              
    text += """
        <a href="/"><i>Главная </i></a>
        <p>
        <a href = "/items"> <i>Перейти к каталогу товаров</i> </a>
        
            """
    return HttpResponse(text)

def item_list(request):
    print(type(request))
    print(vars(request))
    text = """
        <h1>"Каталог товаров"</h1>
    """
    for item in items:

        text += f"""           
            <p><strong>Товар №{item['id']}</strong> - <a href="/items/{item['id']}"> <i>{item['name']}</i></a></p> 
        """              
    text +=  """<a href="/"><i>Главная </i></a>"""
    return HttpResponse(text)
    # return HttpResponse(f"Вот оно: {i}")    

def one_item(request,item_id):
    print(type(request))
    print(vars(request))
    text = """
            <h1>"Карточка товара"</h1>
    """
    for item in items:
        if item["id"] == item_id:
            text +=  f"""<p>Товар с id = {item["id"]} - {item["name"]}</p>     """  
            return HttpResponse(text + """<a href = "/items"> Перейти к каталогу товаров </a>""" )
    text += f'<p class: redtext>Товар с id={item_id} - не найден</p>'
    return HttpResponse( text + """<a href = "/items"> Перейти к каталогу товаров </a>""" ) 
    # return HttpResponse(f"Вот оно: {item_id}")
