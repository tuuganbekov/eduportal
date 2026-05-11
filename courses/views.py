from rest_framework.decorators import api_view
from rest_framework import response, status, views

from courses.models import Course, Teacher
from courses.serializers import CourseSerializer

# function based views aka fbv

'''
def some_view(client_request):
    если GET запрос то выдать список курсов из таблицы
        - Делаем запрос на бд чтоб достать список курсов
        - Сериализация данных
        - Отправка клиенту сериализованные данные
    если POST запрос то нужно проверить пришедшие данные и потом сохранить
        -  Валидация пришедших данных
'''

@api_view(["GET", "POST"])
def course_list_create_view(request):
    if request.method == "GET":
        courses = Course.objects.all()
        course_serializer = CourseSerializer(courses, many=True)
        return response.Response(course_serializer.data, status=status.HTTP_200_OK)
   
    elif request.method == "POST":
        course_ser = CourseSerializer(data=request.data) #  Валидация пришедших данных
        if course_ser.is_valid(): # если данные корректны
            course_data = course_ser.validated_data # сохраняем корректные данные в переменной
            teacher_id = course_data.pop("teacher") # забираем из данных айди учителя
            teacher = Teacher.objects.get(id=teacher_id) # запрос учителя в бд по айди
            Course.objects.create(**course_ser.validated_data, teacher=teacher) # сохранение курса в бд
            return response.Response({"msg": "Successfully saved"}, status=status.HTTP_201_CREATED)
        else:
            return response.Response(course_ser.errors, status=status.HTTP_400_BAD_REQUEST)


# @api_view(["POST"])
# def echo(request):
#     if request.method == "POST":
#         greeting = request.data.get("greeting")
#         print("request data: ", request.data)
#         data = {
#             "message": greeting
#         }
#         return response.Response(data, status=status.HTTP_201_CREATED)
#     else:
#         return response.Response({"message": "Bad request"}, status=status.HTTP_400_BAD_REQUEST)
    

# @api_view(["POST"])
# def calculate(request):
#     a = request.data.get("a")
#     b = request.data.get("b")
#     oper = request.data.get("operation")

#     if oper == "+":
#         result = a + b
#     elif oper == "-":
#         result = a - b
#     elif oper == "*":
#         result = a * b
#     elif oper == "/":
#         if b == 0:
#             return response.Response({"error": "Zero division error"}, status=status.HTTP_400_BAD_REQUEST)
#         else:
#             result = a / b
#     else:
#         return response.Response({"error": "Invalid operation"}, status=status.HTTP_400_BAD_REQUEST)
    
#     return response.Response({"result": result}, status=status.HTTP_200_OK)


# @api_view(["PUT", "GET", "DELETE", "PATCH"])
# def detail_api_view(request, pk):
#     # some operations with pk
#     return response.Response({"id": pk})


# class CourseListCreateAPIVIew(views.APIView):
#     def get(self, request):
#         return response.Response(COURSES)
    
#     def post(self, request):
#         COURSES.append(request.data)
#         return response.Response(COURSES, status=status.HTTP_201_CREATED)
        