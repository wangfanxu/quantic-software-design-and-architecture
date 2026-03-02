"""
Unit Tests for Refactored Parking Management System.

Tests all major components and design patterns implemented.
"""

import unittest
import sys
from typing import List

# Import refactored modules
from Vehicle import Vehicle, Car, Motorcycle, Truck
from ElectricVehicle import ElectricVehicle, ElectricCar, ElectricBike
from VehicleFactory import VehicleFactory
from SearchStrategy import (
    SearchByColor, SearchByRegistration, SearchByMake, SearchByModel,
    VehicleSearchContext
)
from ParkingLotCore import ParkingLotManager, ParkingLotLevel, ParkingLotObserver


class TestVehicleHierarchy(unittest.TestCase):
    """Test the refactored vehicle class hierarchy."""
    
    def test_car_creation(self):
        """Test creating a regular car."""
        car = Car("ABC123", "Toyota", "Camry", "Blue")
        self.assertEqual(car.registration_number, "ABC123")
        self.assertEqual(car.make, "Toyota")
        self.assertEqual(car.model, "Camry")
        self.assertEqual(car.color, "Blue")
        self.assertEqual(car.get_type(), "Car")
        self.assertEqual(car.get_size(), 2)
    
    def test_motorcycle_creation(self):
        """Test creating a motorcycle."""
        bike = Motorcycle("XYZ789", "Harley", "Sportster", "Black")
        self.assertEqual(bike.get_type(), "Motorcycle")
        self.assertEqual(bike.get_size(), 1)
    
    def test_electric_car_inheritance(self):
        """Test that ElectricCar properly inherits from ElectricVehicle."""
        ev = ElectricCar("EV123", "Tesla", "Model 3", "Red")
        self.assertIsInstance(ev, ElectricVehicle)
        self.assertIsInstance(ev, Vehicle)
        self.assertEqual(ev.charge_level, 0)
        self.assertEqual(ev.get_type(), "Electric Car")
    
    def test_electric_bike_inheritance(self):
        """Test that ElectricBike properly inherits."""
        ebike = ElectricBike("EB456", "Zero", "SR/F", "White")
        self.assertIsInstance(ebike, ElectricVehicle)
        self.assertEqual(ebike.get_type(), "Electric Motorcycle")
    
    def test_charge_level_property(self):
        """Test charge level management in electric vehicles."""
        ev = ElectricCar("EV999", "Nissan", "Leaf", "Green")
        
        # Test initial charge
        self.assertEqual(ev.charge_level, 0)
        
        # Test setting charge
        ev.charge_level = 50
        self.assertEqual(ev.charge_level, 50)
        
        # Test charge level validation
        with self.assertRaises(ValueError):
            ev.charge_level = 150  # Over 100
        
        with self.assertRaises(ValueError):
            ev.charge_level = -10  # Below 0
    
    def test_charge_level_checks(self):
        """Test charge level checking methods."""
        ev = ElectricCar("EV555", "BMW", "i3", "Blue")
        
        ev.charge_level = 100
        self.assertTrue(ev.is_fully_charged())
        
        ev.charge_level = 15
        self.assertTrue(ev.needs_charging())
        self.assertTrue(ev.needs_charging(threshold=20))
        
        ev.charge_level = 80
        self.assertFalse(ev.needs_charging())


class TestVehicleFactory(unittest.TestCase):
    """Test the Factory Pattern implementation."""
    
    def setUp(self):
        """Set up test factory."""
        self.factory = VehicleFactory()
    
    def test_create_regular_car(self):
        """Test factory creating a regular car."""
        vehicle = self.factory.create_vehicle(
            'car', 'ABC123', 'Honda', 'Accord', 'Silver'
        )
        self.assertIsInstance(vehicle, Car)
        self.assertEqual(vehicle.make, 'Honda')
    
    def test_create_motorcycle(self):
        """Test factory creating a motorcycle."""
        vehicle = self.factory.create_vehicle(
            'motorcycle', 'MC123', 'Yamaha', 'R1', 'Blue'
        )
        self.assertIsInstance(vehicle, Motorcycle)
    
    def test_create_electric_car(self):
        """Test factory creating an electric car."""
        vehicle = self.factory.create_vehicle(
            'electric_car', 'EV123', 'Tesla', 'Model S', 'Black'
        )
        self.assertIsInstance(vehicle, ElectricCar)
        self.assertIsInstance(vehicle, ElectricVehicle)
    
    def test_create_electric_bike(self):
        """Test factory creating an electric bike."""
        vehicle = self.factory.create_vehicle(
            'electric_bike', 'EB123', 'Zero', 'SR', 'Red'
        )
        self.assertIsInstance(vehicle, ElectricBike)
    
    def test_create_from_params(self):
        """Test factory creating from boolean parameters."""
        # Regular car
        vehicle1 = self.factory.create_vehicle_from_params(
            'CAR1', 'Ford', 'Focus', 'White',
            is_electric=False, is_motorcycle=False
        )
        self.assertIsInstance(vehicle1, Car)
        
        # Electric car
        vehicle2 = self.factory.create_vehicle_from_params(
            'CAR2', 'Tesla', 'Model X', 'Blue',
            is_electric=True, is_motorcycle=False
        )
        self.assertIsInstance(vehicle2, ElectricCar)
        
        # Motorcycle
        vehicle3 = self.factory.create_vehicle_from_params(
            'BIKE1', 'Honda', 'CBR', 'Red',
            is_electric=False, is_motorcycle=True
        )
        self.assertIsInstance(vehicle3, Motorcycle)
        
        # Electric bike
        vehicle4 = self.factory.create_vehicle_from_params(
            'BIKE2', 'Zero', 'DS', 'Green',
            is_electric=True, is_motorcycle=True
        )
        self.assertIsInstance(vehicle4, ElectricBike)
    
    def test_invalid_vehicle_type(self):
        """Test factory with invalid vehicle type."""
        with self.assertRaises(ValueError):
            self.factory.create_vehicle(
                'spaceship', 'X123', 'Boeing', '747', 'White'
            )
    
    def test_get_available_types(self):
        """Test getting available vehicle types."""
        types = self.factory.get_available_types()
        self.assertIn('car', types)
        self.assertIn('electric_car', types)
        self.assertIn('motorcycle', types)


class TestSearchStrategy(unittest.TestCase):
    """Test the Strategy Pattern implementation."""
    
    def setUp(self):
        """Set up test vehicles."""
        self.vehicles = [
            Car('ABC123', 'Toyota', 'Camry', 'Blue'),
            Car('XYZ789', 'Honda', 'Accord', 'Blue'),
            Motorcycle('MC001', 'Harley', 'Sportster', 'Black'),
            Car('DEF456', 'Toyota', 'Corolla', 'Red'),
            None,  # Empty slot
            ElectricCar('EV001', 'Tesla', 'Model 3', 'Blue'),
        ]
    
    def test_search_by_color(self):
        """Test searching by color."""
        strategy = SearchByColor()
        results = strategy.search(self.vehicles, 'Blue')
        self.assertEqual(results, [1, 2, 6])  # Slots 1, 2, and 6
    
    def test_search_by_color_case_insensitive(self):
        """Test color search is case-insensitive."""
        strategy = SearchByColor()
        results = strategy.search(self.vehicles, 'BLUE')
        self.assertEqual(len(results), 3)
    
    def test_search_by_registration(self):
        """Test searching by registration number."""
        strategy = SearchByRegistration()
        results = strategy.search(self.vehicles, 'ABC123')
        self.assertEqual(results, [1])
    
    def test_search_by_registration_not_found(self):
        """Test registration search with no match."""
        strategy = SearchByRegistration()
        results = strategy.search(self.vehicles, 'NOTFOUND')
        self.assertEqual(results, [])
    
    def test_search_by_make(self):
        """Test searching by make."""
        strategy = SearchByMake()
        results = strategy.search(self.vehicles, 'Toyota')
        self.assertEqual(results, [1, 4])
    
    def test_search_by_model(self):
        """Test searching by model."""
        strategy = SearchByModel()
        results = strategy.search(self.vehicles, 'Camry')
        self.assertEqual(results, [1])
    
    def test_search_context(self):
        """Test VehicleSearchContext with different strategies."""
        context = VehicleSearchContext()
        
        # Test with color strategy
        context.strategy = SearchByColor()
        results = context.execute_search(self.vehicles, 'Blue')
        self.assertEqual(len(results), 3)
        
        # Switch to registration strategy
        context.strategy = SearchByRegistration()
        results = context.execute_search(self.vehicles, 'MC001')
        self.assertEqual(results, [3])
    
    def test_get_registration_numbers(self):
        """Test getting registration numbers by color."""
        context = VehicleSearchContext()
        reg_numbers = context.get_registration_numbers(self.vehicles, 'Blue')
        self.assertIn('ABC123', reg_numbers)
        self.assertIn('XYZ789', reg_numbers)
        self.assertIn('EV001', reg_numbers)
        self.assertEqual(len(reg_numbers), 3)


class TestParkingLotLevel(unittest.TestCase):
    """Test the ParkingLotLevel class."""
    
    def setUp(self):
        """Set up a parking level."""
        self.level = ParkingLotLevel(level_number=1, regular_capacity=10, ev_capacity=5)
    
    def test_level_initialization(self):
        """Test level is properly initialized."""
        self.assertEqual(self.level.level_number, 1)
        self.assertEqual(self.level.regular_capacity, 10)
        self.assertEqual(self.level.ev_capacity, 5)
        self.assertEqual(self.level.get_occupied_regular_count(), 0)
        self.assertEqual(self.level.get_occupied_ev_count(), 0)
    
    def test_park_regular_vehicle(self):
        """Test parking a regular vehicle."""
        car = Car('ABC123', 'Toyota', 'Camry', 'Blue')
        slot = self.level.park_vehicle(car)
        
        self.assertEqual(slot, 1)  # First slot
        self.assertEqual(self.level.get_occupied_regular_count(), 1)
        self.assertEqual(self.level.get_available_regular_count(), 9)
    
    def test_park_electric_vehicle(self):
        """Test parking an electric vehicle."""
        ev = ElectricCar('EV123', 'Tesla', 'Model 3', 'Red')
        slot = self.level.park_vehicle(ev)
        
        self.assertEqual(slot, 1)
        self.assertEqual(self.level.get_occupied_ev_count(), 1)
        self.assertEqual(self.level.get_available_ev_count(), 4)
    
    def test_park_multiple_vehicles(self):
        """Test parking multiple vehicles."""
        for i in range(3):
            car = Car(f'CAR{i}', 'Toyota', 'Camry', 'Blue')
            slot = self.level.park_vehicle(car)
            self.assertEqual(slot, i + 1)
        
        self.assertEqual(self.level.get_occupied_regular_count(), 3)
    
    def test_park_when_full(self):
        """Test parking when lot is full."""
        # Fill all regular slots
        for i in range(10):
            car = Car(f'CAR{i}', 'Toyota', 'Camry', 'Blue')
            self.level.park_vehicle(car)
        
        # Try to park one more
        car = Car('EXTRA', 'Honda', 'Accord', 'Red')
        slot = self.level.park_vehicle(car)
        
        self.assertIsNone(slot)  # Should fail
    
    def test_remove_vehicle(self):
        """Test removing a vehicle."""
        car = Car('ABC123', 'Toyota', 'Camry', 'Blue')
        slot = self.level.park_vehicle(car)
        
        # Remove the vehicle
        success = self.level.remove_vehicle(slot, is_ev=False)
        self.assertTrue(success)
        self.assertEqual(self.level.get_occupied_regular_count(), 0)
    
    def test_remove_nonexistent_vehicle(self):
        """Test removing from empty slot."""
        success = self.level.remove_vehicle(5, is_ev=False)
        self.assertFalse(success)
    
    def test_is_empty(self):
        """Test checking if level is empty."""
        self.assertTrue(self.level.is_empty())
        
        car = Car('ABC123', 'Toyota', 'Camry', 'Blue')
        self.level.park_vehicle(car)
        
        self.assertFalse(self.level.is_empty())
    
    def test_search_vehicles(self):
        """Test searching vehicles in a level."""
        # Park some vehicles
        car1 = Car('ABC123', 'Toyota', 'Camry', 'Blue')
        car2 = Car('XYZ789', 'Honda', 'Accord', 'Blue')
        car3 = Car('DEF456', 'Toyota', 'Corolla', 'Red')
        
        self.level.park_vehicle(car1)
        self.level.park_vehicle(car2)
        self.level.park_vehicle(car3)
        
        # Search by color
        blue_slots = self.level.search_vehicles('color', 'Blue', is_ev=False)
        self.assertEqual(blue_slots, [1, 2])
        
        # Search by make
        toyota_slots = self.level.search_vehicles('make', 'Toyota', is_ev=False)
        self.assertEqual(toyota_slots, [1, 3])


class TestSingletonPattern(unittest.TestCase):
    """Test the Singleton Pattern implementation."""
    
    def test_singleton_returns_same_instance(self):
        """Test that multiple calls return the same instance."""
        manager1 = ParkingLotManager()
        manager2 = ParkingLotManager()
        manager3 = ParkingLotManager()
        
        self.assertIs(manager1, manager2)
        self.assertIs(manager2, manager3)
    
    def test_singleton_state_shared(self):
        """Test that state is shared across instances."""
        manager1 = ParkingLotManager()
        manager1.reset_instance()  # Clear any previous state
        
        # Create a parking lot with first instance
        manager1.create_parking_lot(level_number=1, regular_capacity=10, ev_capacity=5)
        
        # Get second instance and check state
        manager2 = ParkingLotManager()
        self.assertEqual(len(manager2.levels), 1)
        self.assertEqual(manager2.levels[0].level_number, 1)


class TestObserverPattern(unittest.TestCase):
    """Test the Observer Pattern implementation."""
    
    def setUp(self):
        """Set up test observer."""
        self.manager = ParkingLotManager()
        self.manager.reset_instance()
        self.events_received = []
        
        class TestObserver(ParkingLotObserver):
            def __init__(self, events_list):
                self.events_list = events_list
            
            def update(self, event_type, data):
                self.events_list.append((event_type, data))
        
        self.observer = TestObserver(self.events_received)
        self.manager.attach_observer(self.observer)
    
    def test_observer_receives_lot_created_event(self):
        """Test observer receives lot creation event."""
        self.manager.create_parking_lot(1, 10, 5)
        
        self.assertEqual(len(self.events_received), 1)
        event_type, data = self.events_received[0]
        self.assertEqual(event_type, 'lot_created')
        self.assertEqual(data['level'], 1)
    
    def test_observer_receives_vehicle_parked_event(self):
        """Test observer receives vehicle parked event."""
        self.manager.create_parking_lot(1, 10, 5)
        self.events_received.clear()  # Clear creation event
        
        result = self.manager.park_vehicle(
            'ABC123', 'Toyota', 'Camry', 'Blue',
            is_electric=False, is_motorcycle=False, level_number=1
        )
        
        self.assertIsNotNone(result)
        self.assertEqual(len(self.events_received), 1)
        event_type, data = self.events_received[0]
        self.assertEqual(event_type, 'vehicle_parked')
    
    def test_observer_detach(self):
        """Test detaching an observer."""
        self.manager.detach_observer(self.observer)
        self.manager.create_parking_lot(2, 5, 2)
        
        self.assertEqual(len(self.events_received), 0)  # No events received


class TestParkingLotManager(unittest.TestCase):
    """Test the ParkingLotManager class."""
    
    def setUp(self):
        """Set up a fresh manager for each test."""
        self.manager = ParkingLotManager()
        self.manager.reset_instance()
        self.manager.create_parking_lot(1, 10, 5)
    
    def test_create_parking_lot(self):
        """Test creating a parking lot."""
        success = self.manager.create_parking_lot(2, 15, 8)
        self.assertTrue(success)
        self.assertEqual(len(self.manager.levels), 2)
    
    def test_create_duplicate_level(self):
        """Test creating a duplicate level fails."""
        success = self.manager.create_parking_lot(1, 10, 5)
        self.assertFalse(success)  # Level 1 already exists
    
    def test_park_and_retrieve_vehicle(self):
        """Test parking a vehicle and retrieving info."""
        result = self.manager.park_vehicle(
            'ABC123', 'Toyota', 'Camry', 'Blue',
            is_electric=False, is_motorcycle=False
        )
        
        self.assertIsNotNone(result)
        level, slot = result
        self.assertEqual(level, 1)
        self.assertEqual(slot, 1)
    
    def test_park_multiple_vehicles(self):
        """Test parking multiple vehicles."""
        for i in range(5):
            result = self.manager.park_vehicle(
                f'CAR{i}', 'Toyota', 'Camry', 'Blue',
                is_electric=False, is_motorcycle=False
            )
            self.assertIsNotNone(result)
        
        vehicles = self.manager.get_all_parked_vehicles()
        self.assertEqual(len(vehicles), 5)
    
    def test_remove_vehicle(self):
        """Test removing a vehicle."""
        # Park a vehicle
        result = self.manager.park_vehicle(
            'ABC123', 'Toyota', 'Camry', 'Blue',
            is_electric=False, is_motorcycle=False
        )
        level, slot = result
        
        # Remove it
        success = self.manager.remove_vehicle(level, slot, is_ev=False)
        self.assertTrue(success)
        
        # Verify it's gone
        vehicles = self.manager.get_all_parked_vehicles()
        self.assertEqual(len(vehicles), 0)
    
    def test_search_across_levels(self):
        """Test searching across multiple levels."""
        # Create another level
        self.manager.create_parking_lot(2, 10, 5)
        
        # Park vehicles on different levels
        self.manager.park_vehicle(
            'ABC123', 'Toyota', 'Camry', 'Blue',
            is_electric=False, is_motorcycle=False, level_number=1
        )
        self.manager.park_vehicle(
            'XYZ789', 'Honda', 'Accord', 'Blue',
            is_electric=False, is_motorcycle=False, level_number=2
        )
        
        # Search by color
        results = self.manager.search_vehicles('color', 'Blue')
        regular_results = results['regular']
        
        self.assertEqual(len(regular_results), 2)
        self.assertIn((1, 1), regular_results)
        self.assertIn((2, 1), regular_results)


def run_tests():
    """Run all tests and display results."""
    # Create test suite
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # Add all test classes
    suite.addTests(loader.loadTestsFromTestCase(TestVehicleHierarchy))
    suite.addTests(loader.loadTestsFromTestCase(TestVehicleFactory))
    suite.addTests(loader.loadTestsFromTestCase(TestSearchStrategy))
    suite.addTests(loader.loadTestsFromTestCase(TestParkingLotLevel))
    suite.addTests(loader.loadTestsFromTestCase(TestSingletonPattern))
    suite.addTests(loader.loadTestsFromTestCase(TestObserverPattern))
    suite.addTests(loader.loadTestsFromTestCase(TestParkingLotManager))
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # Print summary
    print("\n" + "="*70)
    print("TEST SUMMARY")
    print("="*70)
    print(f"Tests run: {result.testsRun}")
    print(f"Successes: {result.testsRun - len(result.failures) - len(result.errors)}")
    print(f"Failures: {len(result.failures)}")
    print(f"Errors: {len(result.errors)}")
    print("="*70)
    
    return result.wasSuccessful()


if __name__ == '__main__':
    success = run_tests()
    sys.exit(0 if success else 1)
