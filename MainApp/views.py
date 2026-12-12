from django.http import HttpResponse
from django.shortcuts import render
from django.http import HttpResponse
from MainApp.models import Item
from django.core.exceptions import ObjectDoesNotExist

# Create your views here.

items = [ 
    {
        "id": 1, 
        "name": "Кроссовки abibas" , 
        "quantity":5
    }, 
    {"id": 2, "name": "Куртка кожаная" , "quantity":2}, 
    {"id": 5, "name": "Coca-cola 1 литр" , "quantity":12}, 
    {"id": 7, "name": "Картофель фри" , "quantity":0}, 
    {"id": 8, "name": "Кепка" ,"quantity":124}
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
    author = {
    "name": "Иван",
    "middle_name": "Петрович",
    "last_name": "Иванов",
    "phone": "8-923-600-01-02",
    "email": "vasya@mail.ru"
    }
    context = {"author": author}
    return render(request, "about.html", context )


def item_list(request):
    # print(type(request))
    # print(vars(request))
    # text = """
    #     <h1>"Каталог товаров"</h1>
    # """
    # for item in items:

    #     text += f"""           
    #         <p><strong>Товар №{item['id']}</strong> - <a href="/items/{item['id']}"> <i>{item['name']}</i></a></p> 
    #     """              
    # text +=  """<a href="/"><i>Главная </i></a>"""
    # return HttpResponse(text)
    # # return HttpResponse(f"Вот оно: {i}")    
    # context = {"items": items}
    #
    items_db = Item.objects.all()
    context = {"items": items_db}
    return render(request, "items_list.html", context )


def one_item(request, item_id):
    # for item in items:
    #     if item["id"] == item_id:
    #         context = {"item": item}
    #         return render(request, "item_page.html", context)
    # return render(request, "error.html", {'errors': [f"Товар с id={item_id} не найден!"]})
    # # return HttpResponse(f"Вот оно: {item_id}")
    try:
        one_item = Item.objects.get(id=item_id)

    except ObjectDoesNotExist: 
        return render(request, "error.html", {'errors': [f"Товар с id={item_id} не найден!"]})
    else:
        item_colors = []
        if one_item.colors.exists():
            item_colors = one_item.colors.all()
        context = {"item": one_item, "colors":item_colors}
        return render(request, "item_page.html", context)
