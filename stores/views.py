from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Employee, Store
from .serializers import EmployeeSerializer, StoreSerializer, AuthEmployeeSerializer


# Create your views here.
class StoreView(APIView):
    def get(self, request):
        stores = Store.objects.all()
        serializer = StoreSerializer(stores, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        store = StoreSerializer(data=request.data)
        if store.is_valid():
            store.save()
            return Response(store.data, status=status.HTTP_201_CREATED)
        return Response(store.errors, status=status.HTTP_400_BAD_REQUEST)


class StoreDetailView(APIView):
    def get(self, request, pk):
        store = Store.objects.get(pk=pk)
        serializer = StoreSerializer(store)
        return Response(serializer.data, status=status.HTTP_200_OK)


class EmployeeView(APIView):
    def get(self, request):
        employees = Employee.objects.all()
        serializer = EmployeeSerializer(employees, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        employee = EmployeeSerializer(data=request.data)
        if employee.is_valid():
            employee.save()
            return Response(employee.data, status=status.HTTP_201_CREATED)
        return Response(employee.errors, status=status.HTTP_400_BAD_REQUEST)


class AuthEmployeeView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user
        employee = Employee.objects.get(user=user)
        serializer = EmployeeSerializer(employee)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        user = request.user

        # Employee모델에서 user을 request.user 기준으로 조회합니다.
        if Employee.objects.filter(user=user):
        # 만약 조회결과 존재한다면 authuser 변수에 True를 할당합니다.
            authuser = True
        else:
            # 만약 조회결과 없다면 authuser 변수에 False를 할당합니다.
            authuser = False

        # 조건부 표현식(ternary expression)방법으로 변수를 지정하는 방법도 있습니다.
        # authuser = True if Employee.objects.filter(user=user) else False

        # authuser의 변수가 Boolean타입(Ture, False)이기 때문에
        # if not authuser:  # 이런방식으로도 사용 가능합니다.
        if authuser == False:
            serilalzer = AuthEmployeeSerializer(data=request.data)

            if serilalzer.is_valid():
                serilalzer.save(user=user)
                return Response(serilalzer.data, status=status.HTTP_201_CREATED)
            return Response(serilalzer.errors, status=status.HTTP_400_BAD_REQUEST)
        else:
            # authuser가 True일 경우 "너 이미 직장 있잖아!" 라는 메세지와 함께
            # HTTP_400_BAD_REQUEST 응답코드를 반환합니다.
            return Response({"message": "너 이미 직장 있잖아!"}, status=status.HTTP_400_BAD_REQUEST)


class EmployeeDetailView(APIView):
    def get(self, request, pk):
        employee = Employee.objects.get(pk=pk)
        serializer = StoreSerializer(employee)
        return Response(serializer.data, status=status.HTTP_200_OK)
