from rest_framework import serializers
from .models import Event, Reservation

class EventSerializer(serializers.ModelSerializer):
    reservations_count = serializers.SerializerMethodField()

    class Meta:
        model =  Event
        fields = '__all__'

    def get_reservations_count(self, obj):
        return obj.reservations.filter(status='confirmed').count()

    def validate(self, data):
        total_seats = data.get(
            'total_seats',
            getattr(self.instance, 'total_seats', None)
        )

        available_seats = data.get(
            'available_seats',
            getattr(self.instance, 'available_seats', None)
        )

        if (
            total_seats is not None
            and available_seats is not None
            and available_seats > total_seats
        ):
            raise serializers.ValidationError(
                'available_seats cannot exceed total_seats.'
            )

        return data


class ReservationSerializer(serializers.ModelSerializer):

    class Meta:
        model = Reservation
        fields = '__all__'
        read_only_fields = ['status', 'created_at']

    def validate_seats_reserved(self, value):
        if value < 1 :
            raise serializers.ValidationError(
                'You must reserve at least one seat'
            )
        return value

    def validate(self, data):
        event = data['event']
        seats_reserved = data['seats_reserved']

        if event.status not in ['upcoming', 'ongoing']:
            raise serializers.ValidationError(
                'Reservations are allowed only for upcoming and ongoing envets.'
            )
        
        if event.available_seats < seats_reserved:
            raise serializers.ValidationError(
                'Not enough seats available.'
            )
        
        return data

    def create(self, validated_data):
        event = validated_data['event']
        seats_reserved = validated_data['seats_reserved']

        event.available_seats -= seats_reserved
        event.save()

        return Reservation.objects.create(**validated_data)
