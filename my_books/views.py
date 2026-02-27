# from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def book_list(request):
    html = """
    <h1>Asosiy bo'lim</h1>
    <h2>Books</h2>
    <a href="pages/Rich Dad Poor Dad"> Rich Dad Poor Dad - book page >> </a> <br>
    <a href="pages/The Richest Man in Babylon"> The Richest Man in Babylon - book page >> </a> <br>
    <a href="pages/Can’t Hurt Me"> Can’t Hurt Me - book page >> </a> <br>
    <a href="pages/O Alquimista"> O Alquimista book page >> </a>
    """
    return HttpResponse(html)

# def second_view(request):
#     html = """
#     <h1>second page</h1>
#     <h2>Ikkinchi bo'lim</h2>
#     <a href="../"> << first page </a>
#     """
#     return HttpResponse(html)

def pages(request,page):
    if page == "Rich Dad Poor Dad":
        html = f"""
            <h1>{page}</h1>
            <p>
            Kitob muallifning ikki “dad” – ya’ni ikki xil fikrlash tarziga ega insonlar bilan o‘sib ulg‘aygani haqida:
            "Poor Dad" (Kambag‘al Dada) – muallifning asl otasi, yuqori ma’lumotli, lekin an’anaviy ishchi fikrlash tarzida yashaydi.
            "Rich Dad" (Boy Dada) – do‘stining otasi, ko‘p pul topgan, ammo maktabdan rasmiy ta’lim olmagan. U moliyaviy erkinlik haqida o‘rgatadi.
            Muallif ushbu ikki odamning pul, aktivlar, passivlar, sarmoya, biznes va ta’limga bo‘lgan yondashuvini solishtiradi.
            </p>
            <a href="../"> << main page </a>
        """

    elif page == "The Richest Man in Babylon":
        html = f"""
            <h1>{page}</h1>
            <p>
            Kitob qadimgi Bobil shahrida yashagan odamlar orqali pulni boshqarish, tejash, investitsiya qilish, va qarzdan chiqish kabi asosiy moliyaviy qoidalarni hikoya shaklida o‘rgatadi.
            Asosiy qahramon – Arkad, Bobilning eng boy odami bo‘lib, u o‘z boylikka qanday erishganini oddiy xalq bilan o‘rtoqlashadi.
            </p>
            <a href="../"> << main page </a>
        """

    elif page == "Can’t Hurt Me":
        html = f"""
            <h1>{page}</h1>
            <p>
            David Goggins – sobiq dengiz askari (Navy SEAL), ultra-marafonchi va rekordchi sportchi.
            U bolalikdagi qiyinchiliklar, zo‘ravonlik, qashshoqlik, ruhiy qiynoqlar orqali qanday qilib o‘zini ruhiy va jismoniy jihatdan eng kuchli odamga aylantirganini hikoya qiladi.
            </p>
            <a href="../"> << main page </a>
        """

    elif page == "O Alquimista":
        html = f"""
            <h1>{page}</h1>
            <p>
            Santiago ismli ispan cho‘poni tushida Misrdagi xazina haqida vahiy ko‘radi va u yerga borishga qaror qiladi.
            Yo‘l davomida u turli odamlar — savdogarlar, shayxlar, alkimyogar bilan uchrashadi. Ular orqali hayotiy saboqlar oladi.
            </p>
            <a href="../"> << main page </a>
        """

    else:
        html = f"""
            <h1>{page}</h1>
        """
    return HttpResponse(html)