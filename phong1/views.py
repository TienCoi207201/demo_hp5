from django.shortcuts import render

# Create your views here.
a =[
    {
      "id": 1,
      "name": "SÁO TRÚC C5",
      "oldPrice": "400000",
      "newPrice": "200000",
      "brand": "JBL",
      "star": "3",
      "link1": "https://nhaccudantoc.com.vn/wp-content/uploads/2022/02/Sao-truc-ngang-dep-4.jpg",
      "description": "SÁO TRÚC C5/ Sáu lỗ",
      "quantity": 1
    },
    {
      "id": 2,
      "name": "SÁO TRÚC Bb4",
      "oldPrice": "400000",
      "newPrice": "200000",
      "star": "4",
      "link1": "https://vn-test-11.slatic.net/p/45e87284c91a0e84d8875eccdd9c622f.jpg_800x800Q100.jpg",
      "description": "SÁO TRÚC Bb4/ Sáu lỗ",
      "quantity": 1
    },
    {
      "id": 3,
      "name": "SÁO TRÚC A4",
      "oldPrice": "400000",
      "newPrice": "200000",
      "star": "5",
      "link1": "https://vn-live-01.slatic.net/original/4997fc2e2b592b1ad55756d3b4b06056.jpg",
      "description": "SÁO TRÚC A4/ Sáu lỗ",
      "quantity": 1
    },
    {
      "id": 4,
      "name": "SÁO MÈO NAM",
      "oldPrice": "400000",
      "newPrice": "200000",
      "star": "5",
      "link1": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTS47YmYrUz48UukBqytKHs-MS4OqQsN4h51_bQ8j3sGA&s",
      "description": "SÁO MÈO NAM ĐƠN DÂN TỘC",
      "quantity": 1
    },
    {
      "id": 5,
      "name": "SÁO MÈO NỮ",
      "oldPrice": "400000",
      "newPrice": "200000",
      "star": "5",
      "link1": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQ97juuYIR8gCE-w58iQZBTG6G65bhZ2qz--w&s",
      "description": "SÁO MÈO NỮ DÂN TỘC",
      "quantity": 1
    },
    {
      "id": 6,
      "name": "SÁO MÈO KÉP",
      "oldPrice": "400000",
      "newPrice": "200000",
      "star": "5",
      "link1": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcT-s-sl8JwuEex-s7WeP-PkH32moJYa9d8SRNESdPvzgw&s",
      "description": "SỰ KẾT HỢP CỦA SÁO MÈO NAM ĐƠN VÀ SÁO MÈO NỮ DÂN TỘC",
      "quantity": 1
    },
]
def home(request):
    return render(request, 'home.html', context= {'data':a})
def login(request):
    return render(request, 'login.html')
def sanphamchitiet(request, pk):
    for i in a:
        if i['id'] == pk:
            return render(request, 'sanphamchitiet.html', context= {'data': i})


