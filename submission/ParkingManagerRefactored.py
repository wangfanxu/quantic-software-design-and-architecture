"""
Parking Manager GUI Application - Refactored Version.

This module provides the graphical user interface for the parking lot management system.
Implements the Observer pattern and MVC principles to separate UI from business logic.

Improvements from the original version:
- Implements Observer Pattern to decouple UI from business logic
- Uses Factory Pattern for vehicle creation
- Leverages Singleton Pattern for parking lot management  
- Applies Strategy Pattern for search operations
- Eliminates global variables using proper OOP encapsulation
- Removes code duplication through better abstraction
- Adds comprehensive error handling and validation
- Includes proper documentation and comments
"""

import tkinter as tk
from tkinter import messagebox
from typing import Optional, Dict
from ParkingLotCore import ParkingLotManager, ParkingLotObserver
from ElectricVehicle import ElectricVehicle


class ParkingLotGUI(ParkingLotObserver):
    """
    Main GUI class for Parking Lot Manager.
    
    Implements the Observer pattern to receive updates from the parking lot
    and update the UI accordingly. Follows MVC principles with clear
    separation between UI and business logic.
    """
    
    # Constants for UI dimensions and styling
    WINDOW_WIDTH = 650
    WINDOW_HEIGHT = 850
    TEXT_FIELD_WIDTH = 70
    TEXT_FIELD_HEIGHT = 15
    ENTRY_WIDTH_SMALL = 6
    ENTRY_WIDTH_MEDIUM = 12
    
    def __init__(self):
        """Initialize the GUI application."""
        self.root = tk.Tk()
        self._configure_window()
        
        # Get singleton instance of parking lot manager
        self.parking_manager = ParkingLotManager()
        self.parking_manager.attach_observer(self)
        
        # Initialize UI variables
        self._init_variables()
        
        # Create UI components
        self._create_widgets()
    
    def _configure_window(self) -> None:
        """Configure the main window properties."""
        self.root.geometry(f"{self.WINDOW_WIDTH}x{self.WINDOW_HEIGHT}")
        self.root.resizable(0, 0)
        self.root.title("Parking Lot Manager - Enhanced Edition")
    
    def _init_variables(self) -> None:
        """Initialize all tkinter variables for form inputs."""
        # Lot creation variables
        self.regular_capacity_var = tk.StringVar()
        self.ev_capacity_var = tk.StringVar()
        self.level_var = tk.StringVar(value="1")
        
        # Vehicle management variables
        self.make_var = tk.StringVar()
        self.model_var = tk.StringVar()
        self.color_var = tk.StringVar()
        self.registration_var = tk.StringVar()
        self.is_electric_var = tk.IntVar(value=0)
        self.is_motorcycle_var = tk.IntVar(value=0)
        
        # Removal variables
        self.slot_number_var = tk.StringVar()
        self.is_ev_removal_var = tk.IntVar(value=0)
        
        # Search variables
        self.search_registration_var = tk.StringVar()
        self.search_color_var = tk.StringVar()
        self.reg_by_color_var = tk.StringVar()
    
    def _create_widgets(self) -> None:
        """Create and layout all GUI widgets."""
        self._create_header()
        self._create_lot_creation_section()
        self._create_vehicle_management_section()
        self._create_search_section()
        self._create_status_section()
        self._create_output_field()
    
    def _create_header(self) -> None:
        """Create the main header."""
        label_head = tk.Label(
            self.root,
            text='Parking Lot Manager - Enhanced',
            font='Arial 14 bold'
        )
        label_head.grid(row=0, column=0, padx=10, columnspan=4)
    
    def _create_lot_creation_section(self) -> None:
        """Create the parking lot creation section."""
        row = 1
        
        # Section header
        tk.Label(
            self.root,
            text='Lot Creation',
            font='Arial 12 bold'
        ).grid(row=row, column=0, padx=10, columnspan=4)
        row += 1
        
        # Regular spaces
        tk.Label(
            self.root,
            text='Number of Regular Spaces',
            font='Arial 12'
        ).grid(row=row, column=0, padx=5)
        
        tk.Entry(
            self.root,
            textvariable=self.regular_capacity_var,
            width=self.ENTRY_WIDTH_SMALL,
            font='Arial 12'
        ).grid(row=row, column=1, padx=4, pady=2)
        
        # EV spaces
        tk.Label(
            self.root,
            text='Number of EV Spaces',
            font='Arial 12'
        ).grid(row=row, column=2, padx=5)
        
        tk.Entry(
            self.root,
            textvariable=self.ev_capacity_var,
            width=self.ENTRY_WIDTH_SMALL,
            font='Arial 12'
        ).grid(row=row, column=3, padx=4, pady=4)
        row += 1
        
        # Floor level
        tk.Label(
            self.root,
            text='Floor Level',
            font='Arial 12'
        ).grid(row=row, column=0, padx=5)
        
        tk.Entry(
            self.root,
            textvariable=self.level_var,
            width=self.ENTRY_WIDTH_SMALL,
            font='Arial 12'
        ).grid(row=row, column=1, padx=4, pady=4)
        row += 1
        
        # Create button
        tk.Button(
            self.root,
            command=self.create_parking_lot,
            text="Create Parking Lot",
            font="Arial 12",
            bg='lightblue',
            fg='black',
            activebackground="teal",
            padx=5,
            pady=5
        ).grid(row=row, column=0, padx=4, pady=4)
        
        self.lot_creation_last_row = row
    
    def _create_vehicle_management_section(self) -> None:
        """Create the vehicle parking and removal section."""
        row = self.lot_creation_last_row + 1
        
        # Section header
        tk.Label(
            self.root,
            text='Car Management',
            font='Arial 12 bold'
        ).grid(row=row, column=0, padx=10, columnspan=4)
        row += 1
        
        # Make and Model
        tk.Label(self.root, text='Make', font='Arial 12').grid(row=row, column=0, padx=5)
        tk.Entry(
            self.root,
            textvariable=self.make_var,
            width=self.ENTRY_WIDTH_MEDIUM,
            font='Arial 12'
        ).grid(row=row, column=1, padx=4, pady=4)
        
        tk.Label(self.root, text='Model', font='Arial 12').grid(row=row, column=2, padx=5)
        tk.Entry(
            self.root,
            textvariable=self.model_var,
            width=self.ENTRY_WIDTH_MEDIUM,
            font='Arial 12'
        ).grid(row=row, column=3, padx=4, pady=4)
        row += 1
        
        # Color and Registration
        tk.Label(self.root, text='Color', font='Arial 12').grid(row=row, column=0, padx=5)
        tk.Entry(
            self.root,
            textvariable=self.color_var,
            width=self.ENTRY_WIDTH_MEDIUM,
            font='Arial 12'
        ).grid(row=row, column=1, padx=4, pady=4)
        
        tk.Label(self.root, text='Registration #', font='Arial 12').grid(row=row, column=2, padx=5)
        tk.Entry(
            self.root,
            textvariable=self.registration_var,
            width=self.ENTRY_WIDTH_MEDIUM,
            font='Arial 12'
        ).grid(row=row, column=3, padx=4, pady=4)
        row += 1
        
        # Checkboxes
        tk.Checkbutton(
            self.root,
            text='Electric',
            variable=self.is_electric_var,
            onvalue=1,
            offvalue=0,
            font='Arial 12'
        ).grid(column=0, row=row, padx=4, pady=4)
        
        tk.Checkbutton(
            self.root,
            text='Motorcycle',
            variable=self.is_motorcycle_var,
            onvalue=1,
            offvalue=0,
            font='Arial 12'
        ).grid(column=1, row=row, padx=4, pady=4)
        row += 1
        
        # Park button
        tk.Button(
            self.root,
            command=self.park_vehicle,
            text="Park Car",
            font="Arial 11",
            bg='lightblue',
            fg='black',
            activebackground="teal",
            padx=5,
            pady=5
        ).grid(column=0, row=row, padx=4, pady=4)
        row += 1
        
        # Removal section
        tk.Label(self.root, text='Slot #', font='Arial 12').grid(row=row, column=0, padx=5)
        tk.Entry(
            self.root,
            textvariable=self.slot_number_var,
            width=self.ENTRY_WIDTH_MEDIUM,
            font='Arial 12'
        ).grid(row=row, column=1, padx=4, pady=4)
        
        tk.Checkbutton(
            self.root,
            text='Remove EV?',
            variable=self.is_ev_removal_var,
            onvalue=1,
            offvalue=0,
            font='Arial 12'
        ).grid(column=2, row=row, padx=4, pady=4)
        row += 1
        
        # Remove button
        tk.Button(
            self.root,
            command=self.remove_vehicle,
            text="Remove Car",
            font="Arial 11",
            bg='lightblue',
            fg='black',
            activebackground="teal",
            padx=5,
            pady=5
        ).grid(column=0, row=row, padx=4, pady=4)
        
        self.vehicle_mgmt_last_row = row
    
    def _create_search_section(self) -> None:
        """Create the search functionality section."""
        row = self.vehicle_mgmt_last_row + 1
        
        # Spacer
        tk.Label(self.root, text="").grid(row=row, column=0)
        row += 1
        
        # Search by registration
        tk.Button(
            self.root,
            command=self.search_by_registration,
            text="Get Slot ID by Registration #",
            font="Arial 11",
            bg='lightblue',
            fg='black',
            activebackground="teal",
            padx=5,
            pady=5
        ).grid(column=0, row=row, padx=4, pady=4)
        
        tk.Entry(
            self.root,
            textvariable=self.search_registration_var,
            width=self.ENTRY_WIDTH_MEDIUM,
            font='Arial 12'
        ).grid(row=row, column=1, padx=4, pady=4)
        
        # Search by color
        tk.Button(
            self.root,
            command=self.search_by_color,
            text="Get Slot ID by Color",
            font="Arial 11",
            bg='lightblue',
            fg='black',
            activebackground="teal",
            padx=5,
            pady=5
        ).grid(column=2, row=row, padx=4, pady=4)
        
        tk.Entry(
            self.root,
            textvariable=self.search_color_var,
            width=self.ENTRY_WIDTH_MEDIUM,
            font='Arial 12'
        ).grid(row=row, column=3, padx=4, pady=4)
        row += 1
        
        # Get registration by color
        tk.Button(
            self.root,
            command=self.get_registration_by_color,
            text="Get Registration # by Color",
            font="Arial 11",
            bg='lightblue',
            fg='black',
            activebackground="teal",
            padx=5,
            pady=5
        ).grid(column=0, row=row, padx=4, pady=4)
        
        tk.Entry(
            self.root,
            textvariable=self.reg_by_color_var,
            width=self.ENTRY_WIDTH_MEDIUM,
            font='Arial 12'
        ).grid(row=row, column=1, padx=4, pady=4)
        
        self.search_last_row = row
    
    def _create_status_section(self) -> None:
        """Create the status display section."""
        row = self.search_last_row + 1
        
        # EV charge status button
        tk.Button(
            self.root,
            command=self.show_charge_status,
            text="EV Charge Status",
            font="Arial 11",
            bg='lightblue',
            fg='black',
            activebackground="teal",
            padx=5,
            pady=5
        ).grid(column=2, row=row, padx=4, pady=4)
        row += 1
        
        # Current status button
        tk.Button(
            self.root,
            command=self.show_parking_status,
            text="Current Lot Status",
            font="Arial 11",
            bg='PaleGreen1',
            fg='black',
            activebackground="PaleGreen3",
            padx=5,
            pady=5
        ).grid(column=0, row=row, padx=4, pady=4)
        
        self.status_last_row = row
    
    def _create_output_field(self) -> None:
        """Create the output text field."""
        row = self.status_last_row + 1
        
        self.output_field = tk.Text(
            self.root,
            width=self.TEXT_FIELD_WIDTH,
            height=self.TEXT_FIELD_HEIGHT
        )
        self.output_field.grid(column=0, row=row, padx=10, pady=10, columnspan=4)
    
    def _write_output(self, message: str) -> None:
        """
        Write a message to the output field.
        
        Args:
            message (str): Message to display
        """
        self.output_field.insert(tk.END, message + "\n")
        self.output_field.see(tk.END)  # Auto-scroll to bottom
    
    def _clear_output(self) -> None:
        """Clear the output field."""
        self.output_field.delete('1.0', tk.END)
    
    def _validate_integer_input(self, value: str, field_name: str) -> Optional[int]:
        """
        Validate and convert string input to integer.
        
        Args:
            value (str): Input value
            field_name (str): Name of the field for error messages
            
        Returns:
            Optional[int]: Converted integer or None if invalid
        """
        try:
            int_value = int(value)
            if int_value <= 0:
                messagebox.showerror("Invalid Input", f"{field_name} must be positive")
                return None
            return int_value
        except ValueError:
            messagebox.showerror("Invalid Input", f"{field_name} must be a valid number")
            return None
    
    # Command handlers (Controller methods)
    
    def create_parking_lot(self) -> None:
        """Handle parking lot creation request."""
        regular_capacity = self._validate_integer_input(
            self.regular_capacity_var.get(),
            "Regular capacity"
        )
        if regular_capacity is None:
            return
        
        ev_capacity = self._validate_integer_input(
            self.ev_capacity_var.get(),
            "EV capacity"
        )
        if ev_capacity is None:
            return
        
        level = self._validate_integer_input(
            self.level_var.get(),
            "Floor level"
        )
        if level is None:
            return
        
        success = self.parking_manager.create_parking_lot(
            level,
            regular_capacity,
            ev_capacity
        )
        
        if success:
            self._write_output(
                f"Created parking lot with {regular_capacity} regular slots "
                f"and {ev_capacity} EV slots on level: {level}"
            )
        else:
            messagebox.showerror(
                "Error",
                f"Level {level} already exists"
            )
    
    def park_vehicle(self) -> None:
        """Handle vehicle parking request."""
        # Validate inputs
        registration = self.registration_var.get().strip()
        if not registration:
            messagebox.showerror("Invalid Input", "Registration number is required")
            return
        
        make = self.make_var.get().strip()
        if not make:
            messagebox.showerror("Invalid Input", "Make is required")
            return
        
        model = self.model_var.get().strip()
        if not model:
            messagebox.showerror("Invalid Input", "Model is required")
            return
        
        color = self.color_var.get().strip()
        if not color:
            messagebox.showerror("Invalid Input", "Color is required")
            return
        
        # Get checkbox values
        is_electric = bool(self.is_electric_var.get())
        is_motorcycle = bool(self.is_motorcycle_var.get())
        
        # Get level (using the first available level or the one specified)
        level = int(self.level_var.get()) if self.level_var.get() else None
        
        # Attempt to park the vehicle
        result = self.parking_manager.park_vehicle(
            registration, make, model, color,
            is_electric, is_motorcycle, level
        )
        
        if result is not None:
            level_num, slot_num = result
            vehicle_type = "Electric " if is_electric else ""
            vehicle_type += "Motorcycle" if is_motorcycle else "Car"
            self._write_output(
                f"Allocated {vehicle_type} to Level {level_num}, Slot {slot_num}"
            )
            # Clear form
            self._clear_vehicle_form()
        else:
            messagebox.showerror(
                "Parking Full",
                "Sorry, parking lot is full or the specified level doesn't exist"
            )
    
    def remove_vehicle(self) -> None:
        """Handle vehicle removal request."""
        slot_number = self._validate_integer_input(
            self.slot_number_var.get(),
            "Slot number"
        )
        if slot_number is None:
            return
        
        level = int(self.level_var.get())
        is_ev = bool(self.is_ev_removal_var.get())
        
        success = self.parking_manager.remove_vehicle(level, slot_number, is_ev)
        
        if success:
            slot_type = "EV" if is_ev else "Regular"
            self._write_output(
                f"{slot_type} slot {slot_number} on level {level} is now free"
            )
            self.slot_number_var.set("")
        else:
            messagebox.showerror(
                "Error",
                f"Unable to remove vehicle from slot {slot_number}"
            )
    
    def search_by_registration(self) -> None:
        """Handle search by registration number."""
        registration = self.search_registration_var.get().strip()
        if not registration:
            messagebox.showerror("Invalid Input", "Registration number is required")
            return
        
        results = self.parking_manager.search_vehicles('registration', registration)
        
        output = "Search Results:\n"
        found = False
        
        if results['regular']:
            for level, slot in results['regular']:
                output += f"Regular: Level {level}, Slot {slot}\n"
                found = True
        
        if results['electric']:
            for level, slot in results['electric']:
                output += f"Electric: Level {level}, Slot {slot}\n"
                found = True
        
        if not found:
            output += "No vehicles found with that registration number\n"
        
        self._write_output(output)
    
    def search_by_color(self) -> None:
        """Handle search by color."""
        color = self.search_color_var.get().strip()
        if not color:
            messagebox.showerror("Invalid Input", "Color is required")
            return
        
        results = self.parking_manager.search_vehicles('color', color)
        
        output = f"Vehicles with color '{color}':\n"
        
        if results['regular']:
            output += "Regular slots: " + ", ".join(
                [f"L{level}S{slot}" for level, slot in results['regular']]
            ) + "\n"
        
        if results['electric']:
            output += "Electric slots: " + ", ".join(
                [f"L{level}S{slot}" for level, slot in results['electric']]
            ) + "\n"
        
        if not results['regular'] and not results['electric']:
            output += "No vehicles found\n"
        
        self._write_output(output)
    
    def get_registration_by_color(self) -> None:
        """Handle get registration numbers by color."""
        color = self.reg_by_color_var.get().strip()
        if not color:
            messagebox.showerror("Invalid Input", "Color is required")
            return
        
        # Get all vehicles with matching color
        results = self.parking_manager.search_vehicles('color', color)
        
        reg_numbers_regular = []
        reg_numbers_ev = []
        
        # Get registration numbers from results
        for level, slot in results['regular']:
            level_obj = self.parking_manager.get_level(level)
            if level_obj:
                vehicle = level_obj.regular_slots[slot - 1]
                if vehicle:
                    reg_numbers_regular.append(vehicle.registration_number)
        
        for level, slot in results['electric']:
            level_obj = self.parking_manager.get_level(level)
            if level_obj:
                vehicle = level_obj.ev_slots[slot - 1]
                if vehicle:
                    reg_numbers_ev.append(vehicle.registration_number)
        
        output = f"Registration numbers for color '{color}':\n"
        
        if reg_numbers_regular:
            output += "Regular: " + ", ".join(reg_numbers_regular) + "\n"
        
        if reg_numbers_ev:
            output += "Electric: " + ", ".join(reg_numbers_ev) + "\n"
        
        if not reg_numbers_regular and not reg_numbers_ev:
            output += "No vehicles found\n"
        
        self._write_output(output)
    
    def show_parking_status(self) -> None:
        """Display current parking lot status."""
        self._clear_output()
        
        vehicles_info = self.parking_manager.get_all_parked_vehicles()
        
        if not vehicles_info:
            self._write_output("Parking lot is empty")
            return
        
        # Display regular vehicles
        self._write_output("=== REGULAR VEHICLES ===")
        self._write_output("Level\tSlot\tReg No.\t\tColor\t\tMake\t\tModel")
        self._write_output("-" * 70)
        
        regular_vehicles = [v for v in vehicles_info if v['type'] == 'regular']
        for v_info in regular_vehicles:
            vehicle = v_info['vehicle']
            self._write_output(
                f"{v_info['level']}\t{v_info['slot']}\t{vehicle.registration_number}\t\t"
                f"{vehicle.color}\t\t{vehicle.make}\t\t{vehicle.model}"
            )
        
        # Display electric vehicles
        self._write_output("\n=== ELECTRIC VEHICLES ===")
        self._write_output("Level\tSlot\tReg No.\t\tColor\t\tMake\t\tModel")
        self._write_output("-" * 70)
        
        ev_vehicles = [v for v in vehicles_info if v['type'] == 'electric']
        for v_info in ev_vehicles:
            vehicle = v_info['vehicle']
            self._write_output(
                f"{v_info['level']}\t{v_info['slot']}\t{vehicle.registration_number}\t\t"
                f"{vehicle.color}\t\t{vehicle.make}\t\t{vehicle.model}"
            )
    
    def show_charge_status(self) -> None:
        """Display EV charge status."""
        self._clear_output()
        
        vehicles_info = self.parking_manager.get_all_parked_vehicles()
        ev_vehicles = [v for v in vehicles_info if v['type'] == 'electric']
        
        if not ev_vehicles:
            self._write_output("No electric vehicles currently parked")
            return
        
        self._write_output("=== ELECTRIC VEHICLE CHARGE STATUS ===")
        self._write_output("Level\tSlot\tReg No.\t\tCharge %")
        self._write_output("-" * 50)
        
        for v_info in ev_vehicles:
            vehicle = v_info['vehicle']
            if isinstance(vehicle, ElectricVehicle):
                self._write_output(
                    f"{v_info['level']}\t{v_info['slot']}\t"
                    f"{vehicle.registration_number}\t\t{vehicle.charge_level}%"
                )
    
    def _clear_vehicle_form(self) -> None:
        """Clear the vehicle entry form."""
        self.registration_var.set("")
        self.make_var.set("")
        self.model_var.set("")
        self.color_var.set("")
        self.is_electric_var.set(0)
        self.is_motorcycle_var.set(0)
    
    # Observer pattern implementation
    
    def update(self, event_type: str, data: Dict) -> None:
        """
        Receive updates from the parking lot manager.
        
        Implements the Observer pattern to update UI when parking lot changes.
        
        Args:
            event_type (str): Type of event
            data (Dict): Event data
        """
        # This method can be extended to provide real-time UI updates
        # For now, updates are handled through explicit user actions
        pass
    
    def run(self) -> None:
        """Start the GUI event loop."""
        self.root.mainloop()


def main():
    """Main entry point for the application."""
    app = ParkingLotGUI()
    app.run()


if __name__ == '__main__':
    main()
