
"""
Electric Vehicle module for Parking Lot Manager System.

This module provides electric vehicle implementations with charging capabilities.
"""

from abc import abstractmethod
from Vehicle import Vehicle


class ElectricVehicle(Vehicle):
    """
    Base class for electric vehicles with charging capabilities.
    
    Extends Vehicle class with charge level tracking and charging functionality.
    
    Attributes:
        charge_level (int): Current battery charge level (0-100%)
    """
    
    FULL_CHARGE = 100
    EMPTY_CHARGE = 0
    
    def __init__(self, registration_number: str, make: str, model: str, color: str):
        """Initialize an electric vehicle with charge level at 0%."""
        super().__init__(registration_number, make, model, color)
        self._charge_level = self.EMPTY_CHARGE
    
    @property
    def charge_level(self) -> int:
        """Get the current charge level."""
        return self._charge_level
    
    @charge_level.setter
    def charge_level(self, level: int) -> None:
        """
        Set the charge level with validation.
        
        Args:
            level (int): Charge level between 0 and 100
            
        Raises:
            ValueError: If charge level is not between 0 and 100
        """
        if not 0 <= level <= 100:
            raise ValueError(f"Charge level must be between 0 and 100, got {level}")
        self._charge_level = level
    
    def is_fully_charged(self) -> bool:
        """Check if the vehicle is fully charged."""
        return self._charge_level >= self.FULL_CHARGE
    
    def needs_charging(self, threshold: int = 20) -> bool:
        """
        Check if the vehicle needs charging.
        
        Args:
            threshold (int): Minimum acceptable charge level
            
        Returns:
            bool: True if charge level is below threshold
        """
        return self._charge_level < threshold
    
    # Maintain backward compatibility
    @property
    def charge(self) -> int:
        """Legacy property for backward compatibility."""
        return self._charge_level
    
    @charge.setter
    def charge(self, level: int) -> None:
        """Legacy setter for backward compatibility."""
        self.charge_level = level
    
    def __str__(self) -> str:
        """Return string representation including charge level."""
        return f"{super().__str__()} [Charge: {self._charge_level}%]"


class ElectricCar(ElectricVehicle):
    """Electric car implementation."""
    
    def get_type(self) -> str:
        """Return vehicle type."""
        return "Electric Car"
    
    def get_size(self) -> int:
        """Electric cars are medium-sized vehicles."""
        return 2


class ElectricBike(ElectricVehicle):
    """Electric motorcycle/bike implementation."""
    
    def get_type(self) -> str:
        """Return vehicle type."""
        return "Electric Motorcycle"
    
    def get_size(self) -> int:
        """Electric bikes are small vehicles."""
        return 1
