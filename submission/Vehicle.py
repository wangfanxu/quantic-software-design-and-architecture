"""
Vehicle module for Parking Lot Manager System.

This module provides the base Vehicle class and its concrete implementations.
Uses proper inheritance and follows OOP principles.
"""

from abc import ABC, abstractmethod
from typing import Optional


class Vehicle(ABC):
    """
    Abstract base class for all vehicle types.
    
    Attributes:
        registration_number (str): The vehicle's registration number
        make (str): The vehicle manufacturer
        model (str): The vehicle model
        color (str): The vehicle color
    """
    
    def __init__(self, registration_number: str, make: str, model: str, color: str):
        """Initialize a vehicle with its basic properties."""
        self._registration_number = registration_number
        self._make = make
        self._model = model
        self._color = color
    
    @property
    def registration_number(self) -> str:
        """Get the vehicle's registration number."""
        return self._registration_number
    
    @property
    def make(self) -> str:
        """Get the vehicle's make."""
        return self._make
    
    @property
    def model(self) -> str:
        """Get the vehicle's model."""
        return self._model
    
    @property
    def color(self) -> str:
        """Get the vehicle's color."""
        return self._color
    
    @abstractmethod
    def get_type(self) -> str:
        """
        Get the type of vehicle.
        
        Returns:
            str: The vehicle type (e.g., 'Car', 'Motorcycle')
        """
        pass
    
    @abstractmethod
    def get_size(self) -> int:
        """
        Get the size category of the vehicle.
        
        Returns:
            int: Size category (1=small, 2=medium, 3=large)
        """
        pass
    
    def __str__(self) -> str:
        """Return string representation of the vehicle."""
        return (f"{self.get_type()}: {self.registration_number} - "
                f"{self.color} {self.make} {self.model}")
    
    # Maintain backward compatibility with old code
    @property
    def regnum(self) -> str:
        """Legacy property for backward compatibility."""
        return self._registration_number


class Car(Vehicle):
    """Standard car implementation."""
    
    def get_type(self) -> str:
        """Return vehicle type."""
        return "Car"
    
    def get_size(self) -> int:
        """Cars are medium-sized vehicles."""
        return 2


class Truck(Vehicle):
    """Truck implementation."""
    
    def get_type(self) -> str:
        """Return vehicle type."""
        return "Truck"
    
    def get_size(self) -> int:
        """Trucks are large vehicles."""
        return 3


class Motorcycle(Vehicle):
    """Motorcycle implementation."""
    
    def get_type(self) -> str:
        """Return vehicle type."""
        return "Motorcycle"
    
    def get_size(self) -> int:
        """Motorcycles are small vehicles."""
        return 1


class Bus(Vehicle):
    """Bus implementation."""
    
    def get_type(self) -> str:
        """Return vehicle type."""
        return "Bus"
    
    def get_size(self) -> int:
        """Buses are large vehicles."""
        return 3



