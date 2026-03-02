"""
Search Strategy module implementing the Strategy Design Pattern.

This module provides different search strategies for finding vehicles
in the parking lot, eliminating code duplication and promoting flexibility.
"""

from abc import ABC, abstractmethod
from typing import List, Optional, Any
from Vehicle import Vehicle


class SearchStrategy(ABC):
    """
    Abstract base class for search strategies.
    
    Implements the Strategy Design Pattern to allow different search
    algorithms to be used interchangeably.
    """
    
    @abstractmethod
    def search(self, vehicles: List[Optional[Vehicle]], search_value: Any) -> List[int]:
        """
        Search for vehicles matching the criteria.
        
        Args:
            vehicles (List[Optional[Vehicle]]): List of vehicles to search
            search_value (Any): Value to search for
            
        Returns:
            List[int]: List of slot indices matching the criteria
        """
        pass


class SearchByColor(SearchStrategy):
    """Search strategy for finding vehicles by color."""
    
    def search(self, vehicles: List[Optional[Vehicle]], search_value: str) -> List[int]:
        """
        Find all slot indices where vehicles match the specified color.
        
        Args:
            vehicles (List[Optional[Vehicle]]): List of vehicles
            search_value (str): Color to search for
            
        Returns:
            List[int]: List of slot indices (1-based) with matching color
        """
        matching_slots = []
        for index, vehicle in enumerate(vehicles):
            if vehicle is not None and vehicle.color.lower() == search_value.lower():
                matching_slots.append(index + 1)  # Convert to 1-based index
        return matching_slots


class SearchByRegistration(SearchStrategy):
    """Search strategy for finding a vehicle by registration number."""
    
    def search(self, vehicles: List[Optional[Vehicle]], search_value: str) -> List[int]:
        """
        Find the slot index for a vehicle with the specified registration.
        
        Args:
            vehicles (List[Optional[Vehicle]]): List of vehicles
            search_value (str): Registration number to search for
            
        Returns:
            List[int]: List with single slot index if found, empty list otherwise
        """
        for index, vehicle in enumerate(vehicles):
            if (vehicle is not None and 
                vehicle.registration_number.lower() == search_value.lower()):
                return [index + 1]  # Return 1-based index
        return []


class SearchByMake(SearchStrategy):
    """Search strategy for finding vehicles by manufacturer."""
    
    def search(self, vehicles: List[Optional[Vehicle]], search_value: str) -> List[int]:
        """
        Find all slot indices where vehicles match the specified make.
        
        Args:
            vehicles (List[Optional[Vehicle]]): List of vehicles
            search_value (str): Make/manufacturer to search for
            
        Returns:
            List[int]: List of slot indices (1-based) with matching make
        """
        matching_slots = []
        for index, vehicle in enumerate(vehicles):
            if vehicle is not None and vehicle.make.lower() == search_value.lower():
                matching_slots.append(index + 1)
        return matching_slots


class SearchByModel(SearchStrategy):
    """Search strategy for finding vehicles by model."""
    
    def search(self, vehicles: List[Optional[Vehicle]], search_value: str) -> List[int]:
        """
        Find all slot indices where vehicles match the specified model.
        
        Args:
            vehicles (List[Optional[Vehicle]]): List of vehicles
            search_value (str): Model to search for
            
        Returns:
            List[int]: List of slot indices (1-based) with matching model
        """
        matching_slots = []
        for index, vehicle in enumerate(vehicles):
            if vehicle is not None and vehicle.model.lower() == search_value.lower():
                matching_slots.append(index + 1)
        return matching_slots


class VehicleSearchContext:
    """
    Context class that uses a search strategy.
    
    This class maintains a reference to a strategy object and delegates
    the search operation to it, allowing strategies to be swapped at runtime.
    """
    
    def __init__(self, strategy: SearchStrategy = None):
        """
        Initialize the search context with a strategy.
        
        Args:
            strategy (SearchStrategy): The search strategy to use
        """
        self._strategy = strategy
    
    @property
    def strategy(self) -> SearchStrategy:
        """Get the current search strategy."""
        return self._strategy
    
    @strategy.setter
    def strategy(self, strategy: SearchStrategy) -> None:
        """
        Set a new search strategy.
        
        Args:
            strategy (SearchStrategy): The new strategy to use
        """
        self._strategy = strategy
    
    def execute_search(self, vehicles: List[Optional[Vehicle]], 
                      search_value: Any) -> List[int]:
        """
        Execute the search using the current strategy.
        
        Args:
            vehicles (List[Optional[Vehicle]]): List of vehicles to search
            search_value (Any): Value to search for
            
        Returns:
            List[int]: List of matching slot indices
            
        Raises:
            ValueError: If no strategy has been set
        """
        if self._strategy is None:
            raise ValueError("Search strategy not set")
        
        return self._strategy.search(vehicles, search_value)
    
    def get_registration_numbers(self, vehicles: List[Optional[Vehicle]], 
                                search_value: str, 
                                by_color: bool = True) -> List[str]:
        """
        Get registration numbers of vehicles matching criteria.
        
        Args:
            vehicles (List[Optional[Vehicle]]): List of vehicles
            search_value (str): Value to search for
            by_color (bool): Whether to search by color
            
        Returns:
            List[str]: List of registration numbers
        """
        if by_color:
            self.strategy = SearchByColor()
        
        matching_indices = self.execute_search(vehicles, search_value)
        registration_numbers = []
        
        for index in matching_indices:
            vehicle = vehicles[index - 1]  # Convert back to 0-based
            if vehicle is not None:
                registration_numbers.append(vehicle.registration_number)
        
        return registration_numbers
