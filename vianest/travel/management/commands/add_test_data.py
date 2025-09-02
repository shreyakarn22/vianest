from django.core.management.base import BaseCommand
from django.utils import timezone
from datetime import timedelta
from travel.models import TravelOption
import random

class Command(BaseCommand):
    help = 'Add test travel data for specific cities to test search functionality'

    def handle(self, *args, **options):
        # Test cities that should definitely have results
        test_cities = ['Mumbai', 'Delhi', 'Bangalore', 'Chennai', 'Kolkata', 'Hyderabad']
        
        self.stdout.write('Adding test travel data for specific cities...')
        
        for i in range(20):
            source = random.choice(test_cities)
            destination = random.choice([city for city in test_cities if city != source])
            travel_type = random.choice(['FLIGHT', 'TRAIN', 'BUS'])
            
            # Create travel option in next 7 days
            days_ahead = random.randint(1, 7)
            hours_ahead = random.randint(6, 22)
            
            date_time = timezone.now() + timedelta(days=days_ahead, hours=hours_ahead)
            
            # Realistic pricing
            if travel_type == 'FLIGHT':
                price = random.randint(4000, 15000)
                available_seats = random.randint(10, 100)
                travel_id = f"TEST_FL{random.randint(1000, 9999)}"
            elif travel_type == 'TRAIN':
                price = random.randint(300, 3000)
                available_seats = random.randint(20, 200)
                travel_id = f"TEST_TR{random.randint(100, 999)}"
            else:  # BUS
                price = random.randint(200, 1500)
                available_seats = random.randint(15, 40)
                travel_id = f"TEST_BU{random.randint(1000, 9999)}"
            
            # Check if travel_id already exists
            while TravelOption.objects.filter(travel_id=travel_id).exists():
                if travel_type == 'FLIGHT':
                    travel_id = f"TEST_FL{random.randint(1000, 9999)}"
                elif travel_type == 'TRAIN':
                    travel_id = f"TEST_TR{random.randint(100, 999)}"
                else:  # BUS
                    travel_id = f"TEST_BU{random.randint(1000, 9999)}"
            
            TravelOption.objects.create(
                travel_id=travel_id,
                travel_type=travel_type,
                source=source,
                destination=destination,
                date_time=date_time,
                price=price,
                available_seats=available_seats
            )
            
            self.stdout.write(
                self.style.SUCCESS(
                    f'Created test travel: {travel_id} - {travel_type} from {source} to {destination}'
                )
            )
        
        total_count = TravelOption.objects.count()
        self.stdout.write(
            self.style.SUCCESS(
                f'Total travel options in database: {total_count}'
            )
        )
