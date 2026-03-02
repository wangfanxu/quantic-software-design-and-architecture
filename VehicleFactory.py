"""
Vehicle Factory module implementing the Factory Design Pattern.

This module provides a centralized way to create vehicle instances,
decoupling vehicle creation from the business logic.
"""

from typing import Dict, Type, Optional
from Vehicle import Vehicle, Car, Motorcycle, Truck, Bus
from ElectricVehicle import ElectricVehicle, ElectricCar, ElectricBike


class VehicleFactory:
    """
    Factory class for creating vehicle instances.
    
    Implements the Factory Design Pattern to centralize vehicle creation
    and provide a clean interface for instantiating different vehicle types.
    """
    
    # Registry of available vehicle types
    _vehicle_types: Dict[str, Type[Vehicle]] = {
        'car': Car,
        'motorcycle': Motorcycle,
        'truck': Truck,
        'bus': Bus,
        'electric_car': ElectricCar,
        'electric_bike': ElectricBike,
    }
    
    @classmethod
    def create_vehicle(cls, vehicle_type: str, registration_number: str, 
                      make: str, model: str, color: str) -> Optional[Vehicle]:
        """
        Create a vehicle instance based on the specified type.
        
        Args:
            vehicle_type (str): Type of vehicle to create
            registration_number (str): Vehicle registration number
            make (str): Vehicle manufacturer
            model (str): Vehicle model
            color (str): Vehicle color
            
        Returns:
            Vehicle: An instance of the requested vehicle type
            
        Raises:
            ValueError: If vehicle_type is not registered
        """
        vehicle_type_lower = vehicle_type.lower().replace(' ', '_')
        
        vehicle_class = cls._vehicle_types.get(vehicle_type_lower)
        
        if vehicle_class is None:
            raise ValueError(
                f"Unknown vehicle type: {vehicle_type}. "
                f"Available types: {', '.join(cls._vehicle_types.keys())}"
            )
        
        return vehicle_class(registration_number, make, model, color)
    
    @classmethod
    def create_vehicle_from_params(cls, registration_number: str, make: str, 
                                   model: str, color: str, 
                                   is_electric: bool = False, 
                                   is_motorcycle: bool = False) -> Vehicle:
        """
        Create a vehicle based on boolean parameters (backward compatible).
        
        Args:
            registration_number (str): Vehicle registration number
            make (str): Vehicle manufacturer
            model (str): Vehicle model
            color (str): Vehicle color
            is_electric (bool): Whether the vehicle is electric
            is_motorcycle (bool): Whether the vehicle is a motorcycle/bike
            
        Returns:
            Vehicle: An instance of the appropriate vehicle type
        """
        if is_electric:
            vehicle_type = 'electric_bike' if is_motorcycle else 'electric_car'
        else:
            vehicle_type = 'motorcycle' if is_motorcycle else 'car'
        
        return cls.create_vehicle(vehicle_type, registration_number, 
                                 make, model, color)
    
    @classmethod
    def register_vehicle_type(cls, type_name: str, vehicle_class: Type[Vehicle]) -> None:
        """
        Register a new vehicle type with the factory.
        
        This allows for extensibility - new vehicle types can be added
        without modifying the factory's core code.
        
        Args:
            type_name (str): Name to register the vehicle type under
            vehicle_class (Type[Vehicle]): The vehicle class to register
        """
        cls._vehicle_types[type_name.lower()] = vehicle_class
    
    @classmethod
    def get_available_types(cls) -> list:
        """
        Get a list of all available vehicle types.
        
        Returns:
            list: Names of all registered vehicle types
        """
        return list(cls._vehicle_types.keys())
