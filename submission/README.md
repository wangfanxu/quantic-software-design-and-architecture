# EasyParkPlus Parking Management System
## Software Design & Architecture Project

**Author:** fanxu wang
**Course:** Software Design & Architecture

---

## Project Overview

This project refactors and redesigns the EasyParkPlus Parking Lot Manager prototype application, implementing industry-standard design patterns, eliminating anti-patterns, and proposing a scalable microservices architecture for multi-facility operations with EV charging capabilities.
---

## Project Structure

```
software_design/
├── Refactored Code (Improved)
│   ├── ParkingManagerRefactored.py   # NEW: Clean GUI with Observer pattern
│   ├── ParkingLotCore.py             # NEW: Business logic (Singleton + Observer)
│   ├── VehicleFactory.py             # NEW: Factory pattern for vehicle creation
│   ├── SearchStrategy.py             # NEW: Strategy pattern for searches
│   ├── Vehicle.py                    # REFACTORED: Proper inheritance + ABC
│   └── ElectricVehicle.py            # REFACTORED: Fixed inheritance
│
├── Documentation
│   ├── DESIGN_JUSTIFICATION.md              # Comprehensive design explanation
│   ├── DDD_MICROSERVICES_ARCHITECTURE.md    # DDD analysis + microservices design
│   ├── Original_Design_Class_Diagram.puml
│   ├── Original_Design_Sequence_Diagram.puml
│   ├── Refactored_Design_Class_Diagram.puml
│   └── Refactored_Design_Sequence_Diagram.puml
├── README.md                            # This file    
```

---

## Getting Started

### Prerequisites

- **Python 3.8+** (Check version: `python3 --version`)
- **pip** (Python package manager)
- **tkinter** (Usually included with Python)

### Installation
1. **Install dependencies** (if any):
   ```bash
   pip install -r requirements.txt
   ```
   
   *Note: The core application only requires Python standard library.*

2. **Verify Python version:**
   ```bash
   python3 --version
   # Should be 3.8 or higher
   ```

### Running the Application

#### Option 1: Run the Refactored Version (Recommended)

```bash
python3 ParkingManagerRefactored.py
```

This launches the improved GUI with all design patterns implemented.

#### Option 2: Run the Original Version (for comparison)

```bash
python3 ParkingManager.py
```

This runs the original prototype to compare with the refactored version.

---

## 🎮 Using the Application

### Step 1: Create a Parking Lot

1. Enter **Number of Regular Spaces** (e.g., 10)
2. Enter **Number of EV Spaces** (e.g., 5)
3. Enter **Floor Level** (default: 1)
4. Click **"Create Parking Lot"**

### Step 2: Park a Vehicle

1. Enter vehicle details:
   - **Make** (e.g., Toyota)
   - **Model** (e.g., Camry)
   - **Color** (e.g., Blue)
   - **Registration #** (e.g., ABC123)
2. Check **"Electric"** if it's an EV
3. Check **"Motorcycle"** if applicable
4. Click **"Park Car"**

### Step 3: View Parking Status

Click **"Current Lot Status"** to see all parked vehicles.

### Step 4: Search Operations

- **By Registration #:** Enter registration and click "Get Slot ID by Registration #"
- **By Color:** Enter color and click "Get Slot ID by Color"

### Step 5: Remove a Vehicle

1. Enter **Slot #** to vacate
2. Check **"Remove EV?"** if it's an EV slot
3. Click **"Remove Car"**

### Step 6: View EV Charge Status

Click **"EV Charge Status"** to see charging levels of all EVs.

---
