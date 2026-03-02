"""
Parking Lot Core Business Logic Module.

This module implements the core parking lot management functionality
using design patterns including Singleton and Observer patterns.
Separates business logic from UI concerns following MVC principles.
"""

from typing import List, Optional, Dict, Tuple
from threading import Lock
from Vehicle import Vehicle
from ElectricVehicle import ElectricVehicle
from VehicleFactory import VehicleFactory
from SearchStrategy import (
    VehicleSearchContext, SearchByColor, SearchByRegistration,
    SearchByMake, SearchByModel
)


class ParkingLotObserver:
    """
    Observer interface for parking lot events.
    
    Implements the Observer Design Pattern to decouple business logic
    from UI updates and notifications.
    """
    
    def update(self, event_type: str, data: Dict) -> None:
        """
        Receive update notifications from parking lot.
        
        Args:
            event_type (str): Type of event (e.g., 'vehicle_parked', 'vehicle_removed')
            data (Dict): Event data
        """
        pass


class ParkingLotLevel:
    """
    Represents a single level/floor of a parking lot.
    
    Manages regular and electric vehicle slots for one floor.
    """
    
    # Constants for slot status
    EMPTY_SLOT = None
    
    def __init__(self, level_number: int, regular_capacity: int, ev_capacity: int):
        """
        Initialize a parking lot level.
        
        Args:
            level_number (int): The floor level number
            regular_capacity (int): Number of regular vehicle slots
            ev_capacity (int): Number of electric vehicle slots
        """
        self.level_number = level_number
        self.regular_capacity = regular_capacity
        self.ev_capacity = ev_capacity
        
        # Initialize slots as empty (None represents empty slot)
        self._regular_slots: List[Optional[Vehicle]] = [self.EMPTY_SLOT] * regular_capacity
        self._ev_slots: List[Optional[ElectricVehicle]] = [self.EMPTY_SLOT] * ev_capacity
        
        # Search context for using strategy pattern
        self._search_context = VehicleSearchContext()
    
    @property
    def regular_slots(self) -> List[Optional[Vehicle]]:
        """Get the regular slots list."""
        return self._regular_slots
    
    @property
    def ev_slots(self) -> List[Optional[ElectricVehicle]]:
        """Get the electric vehicle slots list."""
        return self._ev_slots
    
    def get_occupied_regular_count(self) -> int:
        """Get count of occupied regular slots."""
        return sum(1 for slot in self._regular_slots if slot is not self.EMPTY_SLOT)
    
    def get_occupied_ev_count(self) -> int:
        """Get count of occupied EV slots."""
        return sum(1 for slot in self._ev_slots if slot is not self.EMPTY_SLOT)
    
    def get_available_regular_count(self) -> int:
        """Get count of available regular slots."""
        return self.regular_capacity - self.get_occupied_regular_count()
    
    def get_available_ev_count(self) -> int:
        """Get count of available EV slots."""
        return self.ev_capacity - self.get_occupied_ev_count()
    
    def is_empty(self) -> bool:
        """Check if the level is completely empty."""
        return (self.get_occupied_regular_count() == 0 and 
                self.get_occupied_ev_count() == 0)
    
    def find_empty_regular_slot(self) -> Optional[int]:
        """
        Find the first available regular slot.
        
        Returns:
            Optional[int]: Index of empty slot (0-based), or None if full
        """
        for index, slot in enumerate(self._regular_slots):
            if slot is self.EMPTY_SLOT:
                return index
        return None
    
    def find_empty_ev_slot(self) -> Optional[int]:
        """
        Find the first available EV slot.
        
        Returns:
            Optional[int]: Index of empty slot (0-based), or None if full
        """
        for index, slot in enumerate(self._ev_slots):
            if slot is self.EMPTY_SLOT:
                return index
        return None
    
    def park_vehicle(self, vehicle: Vehicle) -> Optional[int]:
        """
        Park a vehicle in an appropriate slot.
        
        Args:
            vehicle (Vehicle): The vehicle to park
            
        Returns:
            Optional[int]: Slot number (1-based) if successful, None otherwise
        """
        if isinstance(vehicle, ElectricVehicle):
            slot_index = self.find_empty_ev_slot()
            if slot_index is not None:
                self._ev_slots[slot_index] = vehicle
                return slot_index + 1  # Return 1-based slot number
        else:
            slot_index = self.find_empty_regular_slot()
            if slot_index is not None:
                self._regular_slots[slot_index] = vehicle
                return slot_index + 1  # Return 1-based slot number
        
        return None
    
    def remove_vehicle(self, slot_number: int, is_ev: bool) -> bool:
        """
        Remove a vehicle from a slot.
        
        Args:
            slot_number (int): Slot number (1-based)
            is_ev (bool): Whether it's an EV slot
            
        Returns:
            bool: True if successful, False otherwise
        """
        slot_index = slot_number - 1  # Convert to 0-based
        
        if is_ev:
            if 0 <= slot_index < self.ev_capacity:
                if self._ev_slots[slot_index] is not self.EMPTY_SLOT:
                    self._ev_slots[slot_index] = self.EMPTY_SLOT
                    return True
        else:
            if 0 <= slot_index < self.regular_capacity:
                if self._regular_slots[slot_index] is not self.EMPTY_SLOT:
                    self._regular_slots[slot_index] = self.EMPTY_SLOT
                    return True
        
        return False
    
    def search_vehicles(self, search_type: str, search_value: str, 
                       is_ev: bool = False) -> List[int]:
        """
        Search for vehicles using the strategy pattern.
        
        Args:
            search_type (str): Type of search ('color', 'registration', 'make', 'model')
            search_value (str): Value to search for
            is_ev (bool): Whether to search EV slots
            
        Returns:
            List[int]: List of matching slot numbers (1-based)
        """
        # Select appropriate search strategy
        strategy_map = {
            'color': SearchByColor(),
            'registration': SearchByRegistration(),
            'make': SearchByMake(),
            'model': SearchByModel()
        }
        
        strategy = strategy_map.get(search_type.lower())
        if strategy is None:
            return []
        
        self._search_context.strategy = strategy
        vehicles = self._ev_slots if is_ev else self._regular_slots
        
        return self._search_context.execute_search(vehicles, search_value)
    
    def get_registration_numbers_by_color(self, color: str, 
                                         is_ev: bool = False) -> List[str]:
        """
        Get all registration numbers of vehicles with specified color.
        
        Args:
            color (str): Color to search for
            is_ev (bool): Whether to search EV slots
            
        Returns:
            List[str]: List of registration numbers
        """
        vehicles = self._ev_slots if is_ev else self._regular_slots
        return self._search_context.get_registration_numbers(vehicles, color, by_color=True)


class ParkingLotManager:
    """
    Singleton Parking Lot Manager.
    
    Implements the Singleton Design Pattern to ensure only one instance
    manages the parking lot. Coordinates multiple parking levels and
    notifies observers of changes.
    """
    
    _instance = None
    _lock = Lock()
    
    def __new__(cls):
        """
        Create or return the singleton instance (thread-safe).
        
        Returns:
            ParkingLotManager: The singleton instance
        """
        if cls._instance is None:
            with cls._lock:
                # Double-checked locking pattern
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
                    cls._instance._initialized = False
        return cls._instance
    
    def __init__(self):
        """Initialize the parking lot manager (only once)."""
        if self._initialized:
            return
        
        self._levels: List[ParkingLotLevel] = []
        self._observers: List[ParkingLotObserver] = []
        self._vehicle_factory = VehicleFactory()
        self._initialized = True
    
    def reset_instance(self) -> None:
        """Reset the singleton instance (useful for testing)."""
        if hasattr(self, '_levels'):
            self._levels.clear()
        else:
            self._levels = []
        
        if hasattr(self, '_observers'):
            self._observers.clear()
        else:
            self._observers = []
        
        self._initialized = True  # Keep initialized as True
    
    def create_parking_lot(self, level_number: int, regular_capacity: int, 
                          ev_capacity: int) -> bool:
        """
        Create a new parking lot level.
        
        Args:
            level_number (int): The floor level number
            regular_capacity (int): Number of regular slots
            ev_capacity (int): Number of EV slots
            
        Returns:
            bool: True if successful
        """
        # Check if level already exists
        for level in self._levels:
            if level.level_number == level_number:
                return False
        
        new_level = ParkingLotLevel(level_number, regular_capacity, ev_capacity)
        self._levels.append(new_level)
        
        # Sort levels by level number
        self._levels.sort(key=lambda x: x.level_number)
        
        self._notify_observers('lot_created', {
            'level': level_number,
            'regular_capacity': regular_capacity,
            'ev_capacity': ev_capacity
        })
        
        return True
    
    def park_vehicle(self, registration_number: str, make: str, model: str, 
                    color: str, is_electric: bool = False, 
                    is_motorcycle: bool = False, 
                    level_number: Optional[int] = None) -> Optional[Tuple[int, int]]:
        """
        Park a vehicle in the parking lot.
        
        Args:
            registration_number (str): Vehicle registration number
            make (str): Vehicle make
            model (str): Vehicle model
            color (str): Vehicle color
            is_electric (bool): Whether it's an electric vehicle
            is_motorcycle (bool): Whether it's a motorcycle
            level_number (Optional[int]): Specific level, or None for any available
            
        Returns:
            Optional[Tuple[int, int]]: (level_number, slot_number) if successful, None otherwise
        """
        # Create vehicle using factory pattern
        vehicle = self._vehicle_factory.create_vehicle_from_params(
            registration_number, make, model, color, 
            is_electric, is_motorcycle
        )
        
        # Find available slot
        levels_to_check = (
            [l for l in self._levels if l.level_number == level_number]
            if level_number is not None
            else self._levels
        )
        
        for level in levels_to_check:
            slot_number = level.park_vehicle(vehicle)
            if slot_number is not None:
                self._notify_observers('vehicle_parked', {
                    'vehicle': vehicle,
                    'level': level.level_number,
                    'slot': slot_number
                })
                return (level.level_number, slot_number)
        
        return None
    
    def remove_vehicle(self, level_number: int, slot_number: int, 
                      is_ev: bool) -> bool:
        """
        Remove a vehicle from a parking slot.
        
        Args:
            level_number (int): The floor level
            slot_number (int): The slot number (1-based)
            is_ev (bool): Whether it's an EV slot
            
        Returns:
            bool: True if successful, False otherwise
        """
        level = self._get_level(level_number)
        if level is None:
            return False
        
        success = level.remove_vehicle(slot_number, is_ev)
        
        if success:
            self._notify_observers('vehicle_removed', {
                'level': level_number,
                'slot': slot_number,
                'is_ev': is_ev
            })
        
        return success
    
    def get_all_parked_vehicles(self) -> List[Dict]:
        """
        Get information about all parked vehicles.
        
        Returns:
            List[Dict]: List of vehicle information dictionaries
        """
        vehicles_info = []
        
        for level in self._levels:
            # Regular vehicles
            for index, vehicle in enumerate(level.regular_slots):
                if vehicle is not None:
                    vehicles_info.append({
                        'level': level.level_number,
                        'slot': index + 1,
                        'type': 'regular',
                        'vehicle': vehicle
                    })
            
            # Electric vehicles
            for index, vehicle in enumerate(level.ev_slots):
                if vehicle is not None:
                    vehicles_info.append({
                        'level': level.level_number,
                        'slot': index + 1,
                        'type': 'electric',
                        'vehicle': vehicle
                    })
        
        return vehicles_info
    
    def search_vehicles(self, search_type: str, search_value: str) -> Dict[str, List[Tuple[int, int]]]:
        """
        Search for vehicles across all levels.
        
        Args:
            search_type (str): Type of search ('color', 'registration', 'make', 'model')
            search_value (str): Value to search for
            
        Returns:
            Dict: Dictionary with 'regular' and 'electric' keys containing (level, slot) tuples
        """
        results = {'regular': [], 'electric': []}
        
        for level in self._levels:
            # Search regular slots
            regular_matches = level.search_vehicles(search_type, search_value, is_ev=False)
            for slot in regular_matches:
                results['regular'].append((level.level_number, slot))
            
            # Search EV slots
            ev_matches = level.search_vehicles(search_type, search_value, is_ev=True)
            for slot in ev_matches:
                results['electric'].append((level.level_number, slot))
        
        return results
    
    def attach_observer(self, observer: ParkingLotObserver) -> None:
        """
        Attach an observer to receive notifications.
        
        Args:
            observer (ParkingLotObserver): Observer to attach
        """
        if observer not in self._observers:
            self._observers.append(observer)
    
    def detach_observer(self, observer: ParkingLotObserver) -> None:
        """
        Detach an observer.
        
        Args:
            observer (ParkingLotObserver): Observer to detach
        """
        if observer in self._observers:
            self._observers.remove(observer)
    
    def _notify_observers(self, event_type: str, data: Dict) -> None:
        """
        Notify all observers of an event.
        
        Args:
            event_type (str): Type of event
            data (Dict): Event data
        """
        for observer in self._observers:
            observer.update(event_type, data)
    
    def _get_level(self, level_number: int) -> Optional[ParkingLotLevel]:
        """
        Get a parking level by number.
        
        Args:
            level_number (int): Level number to find
            
        Returns:
            Optional[ParkingLotLevel]: The level if found, None otherwise
        """
        for level in self._levels:
            if level.level_number == level_number:
                return level
        return None
    
    def get_level(self, level_number: int) -> Optional[ParkingLotLevel]:
        """Public accessor for getting a level."""
        return self._get_level(level_number)
    
    @property
    def levels(self) -> List[ParkingLotLevel]:
        """Get all parking levels."""
        return self._levels
