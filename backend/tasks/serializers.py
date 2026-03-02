from rest_framework import serializers
from .models import Task
from django.contrib.auth.models import User

class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = '__all__'
        # O usuário não será enviado no body do JSON, será pego do token logado
        read_only_fields = ['user'] 

    def validate(self, data):
        """
        Regra de negócio: A data de entrega não pode ser anterior à data de início.
        """
        data_inicio = data.get('data_inicio')
        data_entrega = data.get('data_entrega')

        if data_inicio and data_entrega and data_entrega < data_inicio:
            raise serializers.ValidationError({
                "data_entrega": "A data de término não pode ser anterior à data de início."
            })
        
        return data
    



class UserRegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'password']

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password']
        )
        return user   