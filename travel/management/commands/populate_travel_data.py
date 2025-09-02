from django.core.management.base import BaseCommand
from django.utils import timezone
from datetime import timedelta
from travel.models import TravelOption
from bookings.models import Booking
import random

class Command(BaseCommand):
    help = 'Populate database with comprehensive sample travel data'

    def handle(self, *args, **options):
        # Check if there are existing bookings
        existing_bookings = Booking.objects.exists()
        
        if existing_bookings:
            self.stdout.write(
                self.style.WARNING(
                    'Existing bookings found. Cannot delete travel options. '
                    'Adding new travel options without clearing existing data.'
                )
            )
            # Don't delete existing data, just add new ones
            clear_existing = False
        else:
            # Clear existing data only if no bookings exist
            TravelOption.objects.all().delete()
            clear_existing = True
            self.stdout.write('Cleared existing travel options.')
        
        # Major Indian cities with realistic travel patterns
        major_cities = [
            'Mumbai', 'Delhi', 'Bangalore', 'Chennai', 'Kolkata', 'Hyderabad', 
            'Pune', 'Ahmedabad', 'Jaipur', 'Lucknow', 'Kanpur', 'Nagpur', 
            'Indore', 'Thane', 'Bhopal', 'Visakhapatnam', 'Patna', 'Vadodara', 
            'Ghaziabad', 'Ludhiana', 'Agra', 'Nashik', 'Ranchi', 'Faridabad', 
            'Meerut', 'Rajkot', 'Varanasi', 'Srinagar', 'Aurangabad', 'Dhanbad', 
            'Amritsar', 'Allahabad', 'Howrah', 'Coimbatore', 'Jabalpur', 'Gwalior', 
            'Vijayawada', 'Jodhpur', 'Madurai', 'Raipur', 'Kota', 'Guwahati', 
            'Chandigarh', 'Solapur', 'Mysore', 'Tiruchirappalli', 'Bareilly', 
            'Aligarh', 'Moradabad', 'Bhubaneswar', 'Salem', 'Warangal', 'Guntur', 
            'Bhiwandi', 'Saharanpur', 'Gorakhpur', 'Bikaner', 'Amravati', 'Noida', 
            'Jamshedpur', 'Bhilai', 'Cuttack', 'Firozabad', 'Kochi', 'Bhavnagar', 
            'Dehradun', 'Durgapur', 'Asansol', 'Kolhapur', 'Ajmer', 'Jamnagar', 
            'Ujjain', 'Siliguri', 'Jhansi', 'Nellore', 'Jammu', 'Mangalore', 
            'Ambattur', 'Tirunelveli', 'Malegaon', 'Gaya', 'Jalgaon', 'Udaipur', 
            'Tirupur', 'Davanagere', 'Kozhikode', 'Akola', 'Kurnool', 'Bellary', 
            'Patiala', 'Agartala', 'Bhagalpur', 'Muzaffarnagar', 'Bhatpara', 
            'Latur', 'Dhule', 'Rohtak', 'Korba', 'Bhilwara', 'Berhampur', 
            'Muzaffarpur', 'Ahmednagar', 'Mathura', 'Kollam', 'Avadi', 'Kadapa', 
            'Anantapur', 'Bharatpur', 'Bijapur', 'Rampur', 'Shivamogga', 'Ratlam', 
            'Durg', 'Shillong', 'Imphal', 'Katihar', 'Bettiah', 'Purulia', 
            'Hassan', 'Ambala', 'Morvi', 'Raigarh', 'Jalna', 'Parbhani', 
            'Tumkur', 'Bihar Sharif', 'Panipat', 'Darbhanga', 'Bally', 'Jehanabad', 
            'Etawah', 'Hathras', 'Bhind', 'Unnao', 'Vellore', 'Jalpaiguri', 
            'Baranagar', 'Tiruvannamalai', 'Udhagamandalam', 'Shimla', 'Gangtok', 
            'Kohima', 'Aizawl', 'Itanagar', 'Dispur', 'Panaji', 'Port Blair'
        ]
        
        # Travel types with realistic pricing and frequency
        travel_types = [
            ('FLIGHT', 3000, 25000, 0.3),    # 30% of total options
            ('TRAIN', 200, 5000, 0.4),       # 40% of total options  
            ('BUS', 100, 2000, 0.3)          # 30% of total options
        ]
        
        # Generate comprehensive travel data
        total_options = 500  # Increased from 50 to 500
        
        self.stdout.write(f'Generating {total_options} travel options...')
        
        for i in range(total_options):
            # Select travel type based on frequency
            travel_type, min_price, max_price, frequency = random.choices(
                travel_types, 
                weights=[freq for _, _, _, freq in travel_types]
            )[0]
            
            # Generate realistic source and destination (avoid same city)
            source = random.choice(major_cities)
            destination = random.choice([city for city in major_cities if city != source])
            
            # Generate realistic date (next 90 days with more variety)
            days_ahead = random.randint(1, 90)
            hours_ahead = random.randint(0, 23)
            minutes_ahead = random.choice([0, 15, 30, 45])  # Realistic departure times
            
            # Create departure time with realistic patterns
            if travel_type == 'FLIGHT':
                # Flights typically depart between 6 AM and 10 PM
                hours_ahead = random.randint(6, 22)
            elif travel_type == 'TRAIN':
                # Trains can depart at any hour
                hours_ahead = random.randint(0, 23)
            else:  # BUS
                # Buses typically depart between 5 AM and 11 PM
                hours_ahead = random.randint(5, 23)
            
            date_time = timezone.now() + timedelta(
                days=days_ahead, 
                hours=hours_ahead, 
                minutes=minutes_ahead
            )
            
            # Generate realistic pricing based on distance and travel type
            base_price = random.randint(min_price, max_price)
            
            # Adjust price based on distance (simplified calculation)
            city_distance_factor = random.uniform(0.8, 1.5)
            final_price = int(base_price * city_distance_factor)
            
            # Generate realistic seat availability
            if travel_type == 'FLIGHT':
                available_seats = random.randint(0, 180)  # Aircraft capacity
            elif travel_type == 'TRAIN':
                available_seats = random.randint(0, 1000)  # Train capacity
            else:  # BUS
                available_seats = random.randint(0, 50)   # Bus capacity
            
            # Create travel option with realistic ID
            if travel_type == 'FLIGHT':
                travel_id = f"AI{random.randint(1000, 9999)}"  # Air India style
            elif travel_type == 'TRAIN':
                travel_id = f"12{random.randint(100, 999)}"    # Indian Railways style
            else:  # BUS
                travel_id = f"BUS{random.randint(1000, 9999)}" # Bus style
            
            # Check if travel_id already exists
            while TravelOption.objects.filter(travel_id=travel_id).exists():
                if travel_type == 'FLIGHT':
                    travel_id = f"AI{random.randint(1000, 9999)}"
                elif travel_type == 'TRAIN':
                    travel_id = f"12{random.randint(100, 999)}"
                else:  # BUS
                    travel_id = f"BUS{random.randint(1000, 9999)}"
            
            travel = TravelOption.objects.create(
                travel_id=travel_id,
                travel_type=travel_type,
                source=source,
                destination=destination,
                date_time=date_time,
                price=final_price,
                available_seats=available_seats
            )
            
            if i % 50 == 0:  # Progress indicator
                self.stdout.write(
                    self.style.SUCCESS(
                        f'Created {i+1}/{total_options} travel options...'
                    )
                )
        
        # Generate some popular routes with multiple options
        popular_routes = [
            ('Mumbai', 'Delhi'),
            ('Delhi', 'Bangalore'),
            ('Bangalore', 'Chennai'),
            ('Chennai', 'Kolkata'),
            ('Kolkata', 'Mumbai'),
            ('Hyderabad', 'Pune'),
            ('Pune', 'Ahmedabad'),
            ('Ahmedabad', 'Jaipur'),
            ('Jaipur', 'Lucknow'),
            ('Lucknow', 'Kanpur')
        ]
        
        self.stdout.write('Generating popular route variations...')
        
        for source, destination in popular_routes:
            for variation in range(3):  # 3 variations per popular route
                travel_type = random.choice(['FLIGHT', 'TRAIN', 'BUS'])
                
                # Different departure times for same route
                days_ahead = random.randint(1, 30)
                hours_ahead = random.randint(6, 22)
                minutes_ahead = random.choice([0, 15, 30, 45])
                
                date_time = timezone.now() + timedelta(
                    days=days_ahead, 
                    hours=hours_ahead, 
                    minutes=minutes_ahead
                )
                
                # Price variation for same route
                if travel_type == 'FLIGHT':
                    price = random.randint(4000, 18000)
                    available_seats = random.randint(0, 180)
                    travel_id = f"AI{random.randint(1000, 9999)}"
                elif travel_type == 'TRAIN':
                    price = random.randint(300, 4000)
                    available_seats = random.randint(0, 1000)
                    travel_id = f"12{random.randint(100, 999)}"
                else:  # BUS
                    price = random.randint(150, 1800)
                    available_seats = random.randint(0, 50)
                    travel_id = f"BUS{random.randint(1000, 9999)}"
                
                # Check if travel_id already exists
                while TravelOption.objects.filter(travel_id=travel_id).exists():
                    if travel_type == 'FLIGHT':
                        travel_id = f"AI{random.randint(1000, 9999)}"
                    elif travel_type == 'TRAIN':
                        travel_id = f"12{random.randint(100, 999)}"
                    else:  # BUS
                        travel_id = f"BUS{random.randint(1000, 9999)}"
                
                TravelOption.objects.create(
                    travel_id=travel_id,
                    travel_type=travel_type,
                    source=source,
                    destination=destination,
                    date_time=date_time,
                    price=price,
                    available_seats=available_seats
                )
        
        total_created = TravelOption.objects.count()
        self.stdout.write(
            self.style.SUCCESS(
                f'Successfully created {total_created} travel options!'
            )
        )
        
        # Display summary statistics
        flight_count = TravelOption.objects.filter(travel_type='FLIGHT').count()
        train_count = TravelOption.objects.filter(travel_type='TRAIN').count()
        bus_count = TravelOption.objects.filter(travel_type='BUS').count()
        
        self.stdout.write(
            self.style.SUCCESS(
                f'Summary: {flight_count} Flights, {train_count} Trains, {bus_count} Buses'
            )
        )
