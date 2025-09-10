from django.shortcuts import render
from django.shortcuts import render, redirect
from django.views.decorators.http import require_POST
import re
def home(request):   
     return render(request, "core/home.html")
def about(request):   
     return render(request, "core/about.html")
def faq(request):    
     return render(request, "core/faq.html")
def gallery(request): 
     return render(request, "core/gallery.html")
def audifonos(request):
    return render(request, "core/audifonos.html")
def componentes(request):
    return render(request, "core/componentes.html")
def monitores(request):
    return render(request, "core/monitores.html")
def consolas(request):
    return render(request, "core/consolas.html")
def Perifericos(request):
    return render(request, "core/Perifericos.html")


def home(request):
    offers = [
        {
            "name": "ASUS TUF F15 i5/RTX 3050",
            "price": 589990,           # precio actual
            "old_price": 799990,       # precio retail
            "img": "https://cl.store.asus.com/media/catalog/product/e/s/eshop_fx607vj-rl027w_1.png?width=439&height=439&store=es_CL&image-type=image",
        },
        {
            "name": "MSI Katana i7/RTX 4060",
            "price": 899.990,
            "old_price": 1199990,
            "img": "https://encrypted-tbn2.gstatic.com/shopping?q=tbn:ANd9GcQTqlcAATDfNxbZiXBsyRfBf6DmUhe3hT3nJsb8vcHm8Oh8PFCfYcOeF-ASkAIEI4WKq7as2kDzvFpxLC7CapAH2TxE8uHGeWaWTPVl52E2q_L2mmbIxOL-euQ",
        },
        {
            "name": "Acer Nitro 5 Ryzen 7/RTX 4050",
            "price": 729.990,
            "old_price": 999.990,
            "img": "https://images-na.ssl-images-amazon.com/images/I/81lWUzhyBlL.jpg",
        },
         {
            "name": "ROG  Ryzen 7/RTX 4050",
            "price": 900.000,
            "old_price": 1500.0000,
            "img": "https://images-na.ssl-images-amazon.com/images/I/81lWUzhyBlL.jpg",
        },
          {
            "name": "Notebook Acer Gamer Nitro V15 ANV15-51-53W1-1 15.6",
            "price": 900000,
            "old_price": 15000000,
            "img": "https://media.falabella.com/falabellaCL/17452728_01/w=1500,h=1500,fit=pad",
        },
          {
            "name": "Notebook Gamer Victus 15-FA0026LA",
            "price": 900000,
            "old_price": 150000000,
            "img": "https://media.falabella.com/falabellaCL/17084678_1/w=1500,h=1500,fit=pad",
        },
          {
            "name": "Notebook Gamer Legion 5i 10ma Gen Intel Core Ultra 9 32GB RAM 1TB SSD NVIDIA RTX 5070 151 WQXGA",
            "price": 900000,
            "old_price": 15000000,
            "img": "https://media.falabella.com/falabellaCL/145504776_01/w=1500,h=1500,fit=pad",
        },
          {
            "name": "Notebook Gamer ASUS ROG Strix G16 2025 16” AMD Ryzen 9 9955HX RTX 5060, 16GB, 1TB SSD, 165Hz/3ms",
            "price": 900000,
            "old_price": 15000000,
            "img": "https://media.falabella.com/falabellaCL/146239925_01/w=1500,h=1500,fit=pad",
        },
        
        # hay que agregar mas
    ]
    return render(request, "core/home.html", {"offers": offers})


def checkout(request):
    cart = [
        {"name":"ASUS TUF F15","desc":"i5 / RTX 3050","price":"$589.990"},
        {"name":"MSI Katana","desc":"i7 / RTX 4060","price":"$899.990"},
    ]
    total = "$1.489.980"
    return render(request, "core/checkout.html", {"cart": cart, "total": total})

#hay que iterar en caso de que yo quiera agregar mas productos a otros lados
def audifonos(request):
    items = [
        {"name":"HyperX Cloud II","img":"https://m.media-amazon.com/images/I/61PzYfuwOML._AC_SL1500_.jpg","old_price":"$79.990","price":"$59.990"},
        {"name":"Logitech G Pro X","img":"https://encrypted-tbn3.gstatic.com/shopping?q=tbn:ANd9GcQazkOh0w0AZ9mUynaUQymq49KfgCWQoIK_Qhtu23GEXBHh7dg5RzqWuiDkcP6khh80ii362-poFaDNJ3o482kAuua_7ljd56ulCLoKSJxGV8cQVFVZTiGv","old_price":"$129.990","price":"$99.990"},
        {"name":"Headset-Nyko NXBX-4500","img":"https://media.spdigital.cl/thumbnails/products/pci5qx42_86da571b_thumbnail_512.png","old_price":"$89.990","price":"$64.990"},
        {"name":"Corsair HS80 RGB USB","img":"https://media.spdigital.cl/thumbnails/products/21c2tw0y_1d457e17_thumbnail_512.jpg","old_price":"$89.990","price":"$64.990"},
        {"name":"Razer Hammerhead HyperSpeed","img":"https://media.spdigital.cl/thumbnails/products/1747155054650-f1_13bd681f_thumbnail_512.png","old_price":"$89.990","price":"$64.990"},
        {"name":" HyperX Cloud Stinger Core","img":"https://media.spdigital.cl/thumbnails/products/1745962869717-u1_60dc1f84_thumbnail_512.png","old_price":"$89.990","price":"$64.990"},


    ]
        
    return render(request, "core/audifonos.html", {"items": items})



def componentes(request):
    items = [
        {"name":"NVIDIA GeForce RTX 5060 ","img":"https://media.spdigital.cl/thumbnails/products/1754065785631-c4_cdb1ab1e_thumbnail_512.png","old_price":"$79.990","price":"$59.990"},
        {"name":"DDR4 16GB 3200MT/s","img":"https://media.spdigital.cl/thumbnails/products/_xiag1e3_7be5c2ae_thumbnail_512.jpg","old_price":"$89.990","price":"$64.990"},
        {"name":"MSI MAG CORELIQUID-A13-240","img":"https://media.spdigital.cl/thumbnails/products/1741359906883-08072fcd78282f5ccc6f4d8ba661e381b32d3ed5_3eb5f24c_thumbnail_51.jpg","old_price":"$79.990","price":"$59.990"},
        {"name":"Kingston-NV3-1TB-M.2","img":"https://media.spdigital.cl/thumbnails/products/p7qt21dr_cd0369df_thumbnail_512.jpg","old_price":"$79.990","price":"$59.990"},
        {"name":"XYZ Quantum PRO, Vidrio Curvado","img":"https://media.spdigital.cl/thumbnails/products/1752069318675-qp1_adbdd510_thumbnail_512.jpg","old_price":"$79.990","price":"$59.990"},
        {"name":"Thermal Grizzly Kryonaut 1G","img":"https://media.spdigital.cl/thumbnails/products/x7azbcpo_0479ff1c_thumbnail_512.jpg","old_price":"$79.990","price":"$59.990"},
    ]
    return render(request, "core/componentes.html", {"items": items})



def monitores(request):
    items = [
        {"name":"LG 22MR410-B 100Hzm","img":"https://media.spdigital.cl/thumbnails/products/tim_fa2b_3f4bb215_thumbnail_512.jpg","old_price":"$89.990","price":"$64.990"},
        {"name":"Samsung 27 M50D M5","img":"https://media.spdigital.cl/thumbnails/products/196emwpu_23e1d22f_thumbnail_512.png","old_price":"$89.990","price":"$64.990"},
        {"name":"LG UltraGear 24GS60F-B 24","img":"https://media.spdigital.cl/thumbnails/products/_2tv9172_9607819a_thumbnail_512.jpg","old_price":"$89.990","price":"$64.990"},
        {"name":"G27i 27 FHD IPS, 165Hz","img":"https://media.spdigital.cl/thumbnails/products/1736975813955-j4_492a5924_thumbnail_512.png","old_price":"$89.990","price":"$64.990"},
        {"name":"Samsung Odyssey G5 G55C 32","img":"https://media.spdigital.cl/thumbnails/products/de46e63__16cdcb24_thumbnail_512.jpg","old_price":"$89.990","price":"$64.990"},
        {"name":"Ultrawide Curvo LG 34MP65C-B 34","img":"https://media.spdigital.cl/thumbnails/products/jyho6xu9_78536bc0_thumbnail_512.jpg","old_price":"$89.990","price":"$64.990"},



    ]
    return render(request, "core/monitores.html", {"items": items})



def consolas(request):
    items = [
        {"name":"ASUS ROG Ally Ryzen Z1 Extreme","img":"https://media.spdigital.cl/thumbnails/products/1724864557847-c1a75ca59a76076bddc3e9b80c3cfc75_3d2c2d16_thumbnail_512.jpg","old_price":"$89.990","price":"$64.990"},
        {"name":"Nintendo Switch OLED-Blanco","img":"https://media.falabella.com/falabellaCL/123426297_01/w=1500,h=1500,fit=pad","old_price":"$89.990","price":"$64.990"},
        {"name":"PS5 Slim +2 juegos Sony","img":"https://media.falabella.com/falabellaCL/17055793_1/w=1500,h=1500,fit=pad","old_price":"$89.990","price":"$64.990"},
        {"name":"Meta Quest 3S 128GB Lentes","img":"https://media.falabella.com/falabellaCL/144416189_01/w=1500,h=1500,fit=pad","old_price":"$89.990","price":"$64.990"},
        {"name":"Ps5 Hw Bundle Digital Gt7 Astro Sony","img":"https://media.falabella.com/falabellaCL/17481282_1/w=1500,h=1500,fit=pad","old_price":"$89.990","price":"$64.990"},
        {"name":"Consola Msi Claw A1M","img":"https://media.falabella.com/falabellaCL/17178586_1/w=1500,h=1500,fit=pad","old_price":"$89.990","price":"$64.990"},


    ]
    return render(request, "core/consolas.html", {"items": items} )


def Perifericos(request):
    items = [
        {"name":"Redragon Kumara K552","img":"https://media.spdigital.cl/thumbnails/products/c7uk0qcs_d57502a4_thumbnail_512.jpg","old_price":"$89.990","price":"$64.990"},
        {"name":"HyperX Alloy Origins, Mecánico","img":"https://media.spdigital.cl/thumbnails/products/cd4gmue8_14f86972_thumbnail_512.png","old_price":"$89.990","price":"$64.990"},
        {"name":"SteelSeries Apex-100 Membrana","img":"https://media.spdigital.cl/thumbnails/products/agiggjxz_972a467c_thumbnail_512.png","old_price":"$89.990","price":"$64.990"},
        {"name":"Logitech G Pro Mecánico","img":"https://media.spdigital.cl/thumbnails/products/yq9siuc9_a7808d85_thumbnail_512.jpg","old_price":"$89.990","price":"$64.990"},
        {"name":"ASUS ROG Strix Scope RX","img":"https://media.spdigital.cl/thumbnails/products/1751051519656-87460507_0701500643_4969c122_9702d626_thumbnail_512.jpg","old_price":"$89.990","price":"$64.990"},
        {"name":"GameMax KG901, Mecánico","img":"https://media.spdigital.cl/thumbnails/products/1732548430745-o1_80fce61a_thumbnail_512.png","old_price":"$89.990","price":"$64.990"},
    ]
    return render(request, "core/Perifericos.html", {"items": items})



