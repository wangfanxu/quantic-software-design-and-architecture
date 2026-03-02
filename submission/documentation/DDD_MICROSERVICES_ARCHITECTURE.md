# Domain-Driven Design & Microservices Architecture

## EasyParkPlus Parking Management System with EV Charging

**Student:** fanxu wang
**Course:** Software Design & Architecture

---

## Table of Contents

1. [Domain-Driven Design Analysis](#domain-driven-design-analysis)
2. [Core Domain & Subdomains](#core-domain--subdomains)
3. [Bounded Contexts](#bounded-contexts)
4. [Ubiquitous Language](#ubiquitous-language)
5. [Domain Models](#domain-models)
6. [Microservices Architecture](#microservices-architecture)
7. [Service APIs & Endpoints](#service-apis--endpoints)
8. [Database Design](#database-design)
9. [Architecture Diagrams](#architecture-diagrams)

---

## Domain-Driven Design Analysis

### Business Context

EasyParkPlus is a parking lot management company that operates multiple parking facilities across different locations. They are expanding their business to include Electric Vehicle (EV) charging station management as part of their parking services.

### Strategic Goals

1. Manage multiple parking facilities efficiently
2. Provide EV charging services to attract eco-conscious customers
3. Scale operations across multiple locations
4. Integrate with payment systems and third-party services
5. Provide real-time availability and pricing information
6. Support mobile and web applications

---

## Core Domain & Subdomains

### Core Domain

**Parking Space Management** - The primary business capability that differentiates EasyParkPlus.

### Core Subdomains

#### 1. **Parking Operations** (Core)

- **Why Core:** This is the primary business function
- **Complexity:** High - requires real-time tracking, optimization
- **Business Value:** Critical
- **Capabilities:**
  - Space allocation and tracking
  - Vehicle check-in/check-out
  - Multi-level parking management
  - Real-time availability tracking

#### 2. **EV Charging Management** (Core)

- **Why Core:** New differentiating capability, strategic initiative
- **Complexity:** High - requires integration with charging hardware/external services(CPO/CSMS)
- **Business Value:** High - new revenue stream, market differentiation
- **Capabilities:**
  - Charging station availability
  - Charging session management
  - Charging rates and protocols

### Supporting Subdomains

#### 3. **Payment Processing** (Supporting)

- **Why Supporting:** Important but not differentiating
- **Complexity:** Medium - can use third-party solutions
- **Business Value:** High - enables revenue collection
- **Capabilities:**
  - Payment collection (parking + charging)
  - Billing and invoicing
  - Multiple payment methods
  - Receipt generation

#### 4. **Customer Management** (Supporting)

- **Why Supporting:** Standard CRM functionality
- **Complexity:** Low to Medium
- **Business Value:** Medium - supports loyalty and analytics
- **Capabilities:**
  - Customer registration and profiles
  - Loyalty programs
  - Reservation management
  - Customer preferences

#### 5. **Facility Management** (Supporting)

- **Why Supporting:** Operational necessity
- **Complexity:** Medium
- **Business Value:** Medium - supports operations
- **Capabilities:**
  - Parking lot configuration
  - Maintenance scheduling
  - Equipment monitoring
  - Location management

### Generic Subdomains

#### 6. **Authentication & Authorization** (Generic)

- Off-the-shelf Identity Provider (Auth0, Okta, AWS Cognito)
- Standard authentication protocols (OAuth2, JWT)

#### 7. **Notifications** (Generic)

- Email, SMS, push notifications
- Can use third-party services (Twilio, SendGrid)

#### 8. **Analytics & Reporting** (Generic)

- Business intelligence tools
- Standard reporting dashboards

---

## Bounded Contexts

### Context Map Overview

```
┌─────────────────────┐         ┌─────────────────────┐
│  Parking Operations │◄────────┤  Customer Management│
│     Context         │  ACL    │     Context         │
└──────────┬──────────┘         └─────────────────────┘
           │                              │
           │ Shared Kernel                │ ACL
           │                              │
           ▼                              ▼
┌─────────────────────┐         ┌─────────────────────┐
│  EV Charging        │◄────────┤   Payment           │
│     Context         │  ACL    │     Context         │
└──────────┬──────────┘         └─────────────────────┘
           │                              ▲
           │                              │
           │                              │ Conformist
           └──────────────────────────────┘
```

Legend:

- **ACL:** Anti-Corruption Layer - translates between contexts
- **Shared Kernel:** Shared code/models between contexts
- **Conformist:** Downstream context conforms to upstream

---

### 1. Parking Operations Context

**Responsibility:** Manage parking spaces, vehicle parking/leaving, space availability

**Entities:**

- ParkingFacility
- ParkingLevel
- ParkingSpace
- ParkingSession
- Vehicle

**Value Objects:**

- SpaceType (Regular, Compact, Oversized, Handicapped)
- SpaceStatus (Available, Occupied, Reserved, Maintenance)
- Location (Latitude, Longitude, Address)
- TimeRange

**Aggregates:**

- **ParkingFacility Aggregate Root**
  - Contains: ParkingLevels, ParkingSpaces
  - Invariants: Total capacity cannot be exceeded
- **ParkingSession Aggregate Root**
  - Contains: Vehicle, Space, TimeRange
  - Invariants: Session must have valid start time

**Domain Services:**

- SpaceAllocationService
- PricingCalculationService

**Domain Events:**

- VehicleParked
- VehicleLeft
- SpaceStatusChanged
- FacilityCapacityChanged

---

### 2. EV Charging Context

**Responsibility:** Manage EV charging stations, charging sessions, energy distribution

**Entities:**

- ChargingStation
- ChargingEVSE
- ChargingConnector
- ChargingSession
- ElectricVehicle

**Value Objects:**

- ChargeLevel (0-100%)
- ChargingRate (tariff)
- ConnectorType (Type1, Type2, CHAdeMO, CCS, Tesla)
- PowerOutput (Slow, Fast, Rapid)

**Aggregates:**

- **ChargingStation Aggregate Root**
  - Contains: ChargingEVSE, ChargingConnector
  - Invariants: Total power output cannot exceed capacity
- **ChargingSession Aggregate Root**
  - Contains: Vehicle, Port, EnergyConsumed
  - Invariants: Cannot exceed vehicle battery capacity

**Domain Services:**

- LoadBalancingService
- ChargingOptimizationService
- TariffPricingService

**Domain Events:**

- ChargingStarted
- ChargingCompleted
- ChargingInterrupted
- BatteryFullyCharged
- ConnectorAvailable

**Integration Events:**

- ChargingSessionCompleted (→ Payment Context)

---

### 3. Payment Context

**Responsibility:** Handle all payment transactions for parking and charging

**Entities:**

- PaymentTransaction
- Invoice
- PaymentMethod

**Value Objects:**

- Money (Amount, Currency)
- PaymentStatus (Pending, Completed, Failed, Refunded)
- PaymentType (Parking, Charging, Reservation)

**Aggregates:**

- **Invoice Aggregate Root**
  - Contains: LineItems, PaymentTransactions
  - Invariants: Total must match line items

**Domain Services:**

- PaymentProcessingService
- RefundService
- PricingService

**Domain Events:**

- PaymentInitiated
- PaymentCompleted
- PaymentFailed
- RefundIssued

---

### 4. Customer Management Context

**Responsibility:** Manage customer profiles, preferences, loyalty programs

**Entities:**

- Customer
- Vehicle (Customer's vehicle profile)
- Reservation
- LoyaltyAccount

**Value Objects:**

- CustomerType (Guest, Member, Premium)
- ContactInfo (Email, Phone)
- VehicleRegistration

**Aggregates:**

- **Customer Aggregate Root**
  - Contains: Vehicles, Reservations, LoyaltyAccount
  - Invariants: Email must be unique

**Domain Services:**

- ReservationService
- LoyaltyPointsService

**Domain Events:**

- CustomerRegistered
- VehicleRegistered
- ReservationCreated
- LoyaltyPointsEarned

---

### 5. Facility Management Context

**Responsibility:** Configure and maintain parking facilities and equipment

**Entities:**

- Facility
- Equipment
- MaintenanceSchedule
- Staff

**Value Objects:**

- OperatingHours
- MaintenanceStatus
- EquipmentType

**Aggregates:**

- **Facility Aggregate Root**
  - Contains: Equipment, Configuration

**Domain Services:**

- MaintenanceSchedulingService
- ConfigurationService

**Domain Events:**

- MaintenanceRequired
- EquipmentFailure
- FacilityConfigurationChanged

---

## Ubiquitous Language

### Parking Operations Context

| Term                 | Definition                                                         | Usage                                               |
| -------------------- | ------------------------------------------------------------------ | --------------------------------------------------- |
| **Parking Space**    | A designated area where one vehicle can be parked                  | "The parking space is available for occupancy"      |
| **Parking Session**  | The duration from when a vehicle checks in until it checks out     | "The parking session started at 9:00 AM"            |
| **Space Allocation** | The process of assigning an available space to an incoming vehicle | "Space allocation uses a first-available algorithm" |
| **Check-in**         | The event when a vehicle enters the facility and occupies a space  | "Vehicle ABC123 checked in to space A-15"           |
| **Check-out**        | The event when a vehicle leaves the facility                       | "Vehicle ABC123 checked out after 3 hours"          |
| **Occupancy Level**  | The percentage of spaces currently occupied                        | "Current occupancy level is 75%"                    |
| **Space Type**       | Category of parking space (Regular, Compact, EV, Handicapped)      | "This spot is designated as an EV space type"       |

### EV Charging Context

| Term                 | Definition                                                             | Usage                                                        |
| -------------------- | ---------------------------------------------------------------------- | ------------------------------------------------------------ |
| **Charging Station** | A physical installation with one or more EVSEs                         | "Station CS-05 has 4 EVSEs"                                  |
| **EVSE**             | Electric Vehicle Supply Equipment - a charging point with one or more connectors | "EVSE 2 at Station CS-05 is available"                       |
| **Connector**        | The physical plug/socket interface that connects to a vehicle          | "Connector A (Type 2) on EVSE 2 is in use"                   |
| **Charging Session** | The period during which a vehicle is connected and receiving charge    | "The charging session delivered 45 kWh"                      |
| **State of Charge**  | Current battery level expressed as a percentage (0-100%)               | "The vehicle reached 80% state of charge"                    |
| **Charging Rate**    | The speed at which energy is delivered (measured in kW)                | "This EVSE provides a 50 kW charging rate"                   |
| **Connector Type**   | The physical interface standard (Type 2, CCS, CHAdeMO)                 | "This vehicle requires a Type 2 connector type"              |
| **Idle Fee**         | Charge applied when vehicle remains connected after charging completes | "An idle fee is applied after 15 minutes"                    |

### Payment Context

| Term            | Definition                                       | Usage                                            |
| --------------- | ------------------------------------------------ | ------------------------------------------------ |
| **Transaction** | A single payment operation                       | "The transaction was completed successfully"     |
| **Invoice**     | A detailed bill for services rendered            | "The invoice includes parking and charging fees" |
| **Line Item**   | A single charge on an invoice                    | "The line item shows 3 hours of parking"         |
| **Settlement**  | The process of finalizing payment at session end | "Settlement occurs when the vehicle checks out"  |

### Customer Context

| Term               | Definition                                        | Usage                                            |
| ------------------ | ------------------------------------------------- | ------------------------------------------------ |
| **Member**         | A registered customer with a profile              | "Members receive a 10% discount"                 |
| **Guest**          | An unregistered customer using the facility       | "Guests can pay at the exit kiosk"               |
| **Reservation**    | A pre-booked parking space for a future timerange | "The reservation guarantees a space from 2-5 PM" |
| **Loyalty Points** | Rewards earned based on usage                     | "Earn 1 loyalty point per dollar spent"          |

---

## Domain Models

### Parking Operations Context - Domain Model

```
┌─────────────────────────────────────────────────────┐
│         ParkingFacility (Aggregate Root)            │
├─────────────────────────────────────────────────────┤
│ + facilityId: FacilityId                            │
│ + name: String                                      │
│ + location: Location (VO)                           │
│ + totalCapacity: Integer                            │
│ + operatingHours: OperatingHours (VO)               │
├─────────────────────────────────────────────────────┤
│ + addLevel(level: ParkingLevel)                     │
│ + removeLevel(levelId: LevelId)                     │
│ + getCurrentOccupancy(): Integer                    │
│ + findAvailableSpace(spaceType): ParkingSpace       │
└─────────────┬───────────────────────────────────────┘
              │ contains 1..*
              ▼
┌─────────────────────────────────────────────────────┐
│              ParkingLevel (Entity)                  │
├─────────────────────────────────────────────────────┤
│ + levelId: LevelId                                  │
│ + levelNumber: Integer                              │
│ + capacity: Integer                                 │
├─────────────────────────────────────────────────────┤
│ + addSpace(space: ParkingSpace)                     │
│ + getAvailableSpaces(): List<ParkingSpace>          │
└─────────────┬───────────────────────────────────────┘
              │ contains 1..*
              ▼
┌─────────────────────────────────────────────────────┐
│             ParkingSpace (Entity)                   │
├─────────────────────────────────────────────────────┤
│ + spaceId: SpaceId                                  │
│ + spaceNumber: String                               │
│ + spaceType: SpaceType (VO)                         │
│ + status: SpaceStatus (VO)                          │
├─────────────────────────────────────────────────────┤
│ + markOccupied()                                    │
│ + markAvailable()                                   │
│ + isAvailable(): Boolean                            │
└─────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────┐
│        ParkingSession (Aggregate Root)              │
├─────────────────────────────────────────────────────┤
│ + sessionId: SessionId                              │
│ + vehicle: Vehicle                                  │
│ + parkingSpace: ParkingSpaceId (reference)          │
│ + checkInTime: DateTime                             │
│ + checkOutTime: DateTime?                           │
│ + status: SessionStatus (VO)                        │
├─────────────────────────────────────────────────────┤
│ + checkOut()                                        │
│ + calculateDuration(): Duration                     │
│ + calculateFee(): Money                             │
└─────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────┐
│              Vehicle (Entity)                       │
├─────────────────────────────────────────────────────┤
│ + vehicleId: VehicleId                              │
│ + registrationNumber: String                        │
│ + make: String                                      │
│ + model: String                                     │
│ + vehicleType: VehicleType (VO)                     │
└─────────────────────────────────────────────────────┘
```
---

### EV Charging Context - Domain Model

```
┌─────────────────────────────────────────────────────┐
│         ChargingStation (Aggregate Root)            │
├─────────────────────────────────────────────────────┤
│ + stationId: StationId                              │
│ + name: String                                      │
│ + location: Location (VO)                           │
│ + maxPowerOutput: PowerOutput (VO)                  │
│ + status: StationStatus (VO)                        │
├─────────────────────────────────────────────────────┤
│ + addEVSE(evse: ChargingEVSE)                       │
│ + getAvailableEVSEs(): List<ChargingEVSE>           │
│ + getTotalPowerInUse(): Power                       │
│ + balanceLoad()                                     │
└─────────────┬───────────────────────────────────────┘
              │ contains 1..*
              ▼
┌─────────────────────────────────────────────────────┐
│             ChargingEVSE (Entity)                   │
├─────────────────────────────────────────────────────┤
│ + evseId: EVSEId                                    │
│ + evseNumber: Integer                               │
│ + maxPowerOutput: Power (VO)                        │
│ + currentPowerOutput: Power (VO)                    │
│ + status: EVSEStatus (VO)                           │
├─────────────────────────────────────────────────────┤
│ + addConnector(connector: Connector)                │
│ + getAvailableConnectors(): List<Connector>         │
│ + startCharging(vehicle)                            │
│ + stopCharging()                                    │
│ + adjustPower(power: Power)                         │
│ + isAvailable(): Boolean                            │
└─────────────┬───────────────────────────────────────┘
              │ contains 1..*
              ▼
┌─────────────────────────────────────────────────────┐
│             Connector (Entity)                      │
├─────────────────────────────────────────────────────┤
│ + connectorId: ConnectorId                          │
│ + connectorNumber: Integer                          │
│ + connectorType: ConnectorType (VO)                 │
│ + status: ConnectorStatus (VO)                      │
├─────────────────────────────────────────────────────┤
│ + plug()                                            │
│ + unplug()                                          │
│ + isAvailable(): Boolean                            │
└─────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────┐
│        ChargingSession (Aggregate Root)             │
├─────────────────────────────────────────────────────┤
│ + sessionId: ChargingSessionId                      │
│ + vehicle: ElectricVehicle                          │
│ + evseId: EVSEId (reference)                        │
│ + connectorId: ConnectorId (reference)              │
│ + startTime: DateTime                               │
│ + endTime: DateTime?                                │
│ + initialChargeLevel: ChargeLevel (VO)              │
│ + currentChargeLevel: ChargeLevel (VO)              │
│ + targetChargeLevel: ChargeLevel (VO)               │
│ + energyDelivered: Energy (VO)                      │
│ + status: ChargingStatus (VO)                       │
├─────────────────────────────────────────────────────┤
│ + updateChargeLevel(level: ChargeLevel)             │
│ + completeCharging()                                │
│ + interruptCharging()                               │
│ + calculateChargingFee(): Money                     │
│ + calculateDuration(): Duration                     │
└─────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────┐
│           ElectricVehicle (Entity)                  │
├─────────────────────────────────────────────────────┤
│ + vehicleId: VehicleId                              │
│ + registrationNumber: String                        │
│ + make: String                                      │
│ + model: String                                     │
│ + batteryCapacity: Energy (VO)                      │
│ + connectorTypes: List<ConnectorType>               │
└─────────────────────────────────────────────────────┘
```
---

## Microservices Architecture

### Architecture Principles

1. **Bounded Context per Service:** Each microservice aligns with a bounded context
2. **Database per Service:** Each service has its own database
3. **API Gateway Pattern:** Single entry point for clients
4. **Event-Driven Communication:** Asynchronous integration between services
5. **CQRS:** Separate read and write models where beneficial
6. **Service Discovery:** Dynamic service registration and discovery
7. **Circuit Breaker:** Fault tolerance and resilience

---

### High-Level Architecture Diagram

```
┌────────────────────────────────────────────────────────────────────┐
│                         CLIENT LAYER                                │
├────────────────────────────────────────────────────────────────────┤
│  Web App  │  Mobile App  │  Kiosk Interface  │  Admin Portal       │
└─────┬──────────┬──────────────┬─────────────────┬───────────────────┘
      │          │              │                 │
      └──────────┴──────────────┴─────────────────┘
                       │
                       ▼
┌────────────────────────────────────────────────────────────────────┐
│                        API GATEWAY                                  │
│  - Authentication/Authorization                                     │
│  - Rate Limiting                                                    │
│  - Request Routing                                                  │
│  - Response Aggregation                                             │
└─────┬────────────┬───────────┬────────────┬────────────┬───────────┘
      │            │           │            │            │
      ▼            ▼           ▼            ▼            ▼
┌─────────┐  ┌─────────┐ ┌─────────┐ ┌──────────┐ ┌──────────┐
│ Parking │  │   EV    │ │ Payment │ │ Customer │ │ Facility │
│Operations│  │Charging │ │ Service │ │ Service  │ │  Mgmt    │
│ Service │  │ Service │ │         │ │          │ │ Service  │
└────┬────┘  └────┬────┘ └────┬────┘ └────┬─────┘ └────┬─────┘
     │            │           │           │            │
     └────────────┴───────────┴───────────┴────────────┘
                       │
                       ▼
┌────────────────────────────────────────────────────────────────────┐
│                     EVENT BUS (Message Broker)                      │
│  - Apache Kafka / RabbitMQ / AWS EventBridge                        │
│  - Publish/Subscribe Pattern                                        │
│  - Event Sourcing                                                   │
└────────────────────────────────────────────────────────────────────┘
                       │
                       ▼
┌────────────────────────────────────────────────────────────────────┐
│                   INFRASTRUCTURE SERVICES                           │
├─────────────┬──────────────┬──────────────┬──────────────┬─────────┤
│   Identity  │ Notification │   Service    │   Logging    │Analytics│
│   Service   │   Service    │   Discovery  │  & Monitoring│ Service │
│   (Auth0)   │   (Twilio)   │   (Consul)   │  (ELK Stack) │(Grafana)│
└─────────────┴──────────────┴──────────────┴──────────────┴─────────┘
```

---

### Microservices Breakdown

#### 1. Parking Operations Service

**Responsibility:** Manage parking spaces, sessions, and availability

**Technology Stack:**

- **Runtime:** Go/Node.js / Java Spring Boot
- **Database:** PostgreSQL
- **Caching:** Redis
- **Message Queue:** RabbitMQ/Kafka

**Database Schema:**

```sql
Tables:
- facilities
- parking_levels
- parking_spaces
- parking_sessions
- vehicles
```

**External Facing APIs:**

```
POST   /api/v1/facilities/{facilityId}/check-in
POST   /api/v1/facilities/{facilityId}/check-out
GET    /api/v1/facilities/{facilityId}/availability
GET    /api/v1/facilities/{facilityId}/spaces
PUT    /api/v1/spaces/{spaceId}/status
GET    /api/v1/sessions/{sessionId}
GET    /api/v1/facilities/{facilityId}/occupancy
```

**Service-to-Service APIs:**

```
GET    /internal/spaces/{spaceId}
POST   /internal/spaces/{spaceId}/reserve
PUT    /internal/spaces/{spaceId}/release
GET    /internal/sessions/{sessionId}/duration
```

**Published Events:**

- `VehicleCheckedIn`
- `VehicleCheckedOut`
- `SpaceStatusChanged`
- `OccupancyLevelChanged`

**Subscribed Events:**

- `PaymentCompleted` (from Payment Service)
- `ReservationCreated` (from Customer Service)

---

#### 2. EV Charging Service

**Responsibility:** Manage charging stations, sessions, and energy distribution

**Technology Stack:**

- **Runtime:** Go/Node.js / Java Spring Boot
- **Database:** PostgreSQL + TimescaleDB (time-series data)
- **Caching:** Redis
- **Message Queue:** Kafka/RabbitMQ

**Database Schema:**

```sql
Tables:
- charging_stations
- charging_evses
- charging_connectors
- charging_sessions
- electric_vehicles
- power_usage_logs (time-series)
```

**External Facing APIs:**

```
GET    /api/v1/stations
GET    /api/v1/stations/{stationId}
GET    /api/v1/stations/{stationId}/availability
GET    /api/v1/stations/{stationId}/evses
GET    /api/v1/stations/{stationId}/evses/{evseId}/connectors
POST   /api/v1/stations/{stationId}/evses/{evseId}/connectors/{connectorId}/start-charging
POST   /api/v1/stations/{stationId}/evses/{evseId}/connectors/{connectorId}/stop-charging
GET    /api/v1/charging-sessions/{sessionId}
GET    /api/v1/charging-sessions/{sessionId}/status
PUT    /api/v1/charging-sessions/{sessionId}/target-charge
GET    /api/v1/vehicles/{vehicleId}/charging-history
```

**Service-to-Service APIs:**

```
GET    /internal/stations/{stationId}/power-usage
GET    /internal/sessions/{sessionId}/energy-consumed
PUT    /internal/evses/{evseId}/status
PUT    /internal/connectors/{connectorId}/status
```

**Published Events:**

- `ChargingSessionStarted`
- `ChargingSessionCompleted`
- `ChargingInterrupted`
- `BatteryFullyCharged`
- `ConnectorBecameAvailable`
- `EVSEStatusChanged`
- `StationStatusChanged`

**Subscribed Events:**

- `PaymentAuthorized` (from Payment Service)
- `VehicleCheckedIn` (from Parking Operations)
- `VehicleCheckedOut` (from Parking Operations)

**Integration:**

- **OCPP (Open Charge Point Protocol)** for charging station communication
---

#### 3. Payment Service

**Responsibility:** Handle all payment transactions and billing

**Technology Stack:**

- **Runtime:** Java Spring Boot / .NET Core
- **Database:** PostgreSQL
- **Payment Gateway:** Stripe / PayPal / Square
- **Message Queue:** Kafka/RabbitMQ

**Database Schema:**

```sql
Tables:
- payment_transactions
- invoices
- invoice_line_items
- payment_methods
- refunds
```

**External Facing APIs:**

```
POST   /api/v1/payments/authorize
POST   /api/v1/payments/capture
POST   /api/v1/payments/refund
GET    /api/v1/payments/{paymentId}
GET    /api/v1/invoices/{invoiceId}
POST   /api/v1/payment-methods
GET    /api/v1/customers/{customerId}/payment-history
```

**Service-to-Service APIs:**

```
POST   /internal/invoices/create
GET    /internal/invoices/{invoiceId}/status
POST   /internal/payments/validate
GET    /internal/pricing/calculate
```

**Published Events:**

- `PaymentAuthorized`
- `PaymentCompleted`
- `PaymentFailed`
- `RefundIssued`
- `InvoiceGenerated`

**Subscribed Events:**

- `VehicleCheckedOut` (from Parking Operations)
- `ChargingSessionCompleted` (from EV Charging)

**Third-Party Integrations:**

- Stripe API for credit card processing
- PayPal for digital wallet payments
- Tax calculation services

---

#### 4. Customer Management Service

**Responsibility:** Manage customer profiles, vehicles, reservations, loyalty

**Technology Stack:**

- **Runtime:** Node.js / Python Django
- **Database:** MongoDB (flexible schema for customer data)
- **Caching:** Redis
- **Message Queue:** Kafka/RabbitMQ

**Database Collections:**

```
- customers
- customer_vehicles
- reservations
- loyalty_accounts
- preferences
```

**External Facing APIs:**

```
POST   /api/v1/customers/register
PUT    /api/v1/customers/{customerId}
GET    /api/v1/customers/{customerId}
POST   /api/v1/customers/{customerId}/vehicles
GET    /api/v1/customers/{customerId}/vehicles
POST   /api/v1/reservations
GET    /api/v1/reservations/{reservationId}
DELETE /api/v1/reservations/{reservationId}
GET    /api/v1/customers/{customerId}/loyalty
POST   /api/v1/customers/{customerId}/loyalty/redeem
```

**Service-to-Service APIs:**

```
GET    /internal/customers/{customerId}/profile
GET    /internal/customers/by-vehicle/{registrationNumber}
POST   /internal/loyalty/award-points
GET    /internal/reservations/active
```

**Published Events:**

- `CustomerRegistered`
- `VehicleRegistered`
- `ReservationCreated`
- `ReservationCancelled`
- `LoyaltyPointsEarned`
- `LoyaltyPointsRedeemed`

**Subscribed Events:**

- `PaymentCompleted` (award loyalty points)
- `VehicleCheckedIn` (link to customer)

---

#### 5. Facility Management Service

**Responsibility:** Configure facilities, manage equipment, maintenance

**Technology Stack:**

- **Runtime:** Java Spring Boot
- **Database:** PostgreSQL
- **Message Queue:** RabbitMQ

**Database Schema:**

```sql
Tables:
- facilities
- equipment
- maintenance_schedules
- staff
- configurations
```

**External Facing APIs (Admin Only):**

```
POST   /api/v1/facilities
PUT    /api/v1/facilities/{facilityId}
GET    /api/v1/facilities/{facilityId}
POST   /api/v1/facilities/{facilityId}/equipment
PUT    /api/v1/equipment/{equipmentId}/status
POST   /api/v1/maintenance/schedule
GET    /api/v1/maintenance/schedules
POST   /api/v1/staff
GET    /api/v1/facilities/{facilityId}/configuration
```

**Service-to-Service APIs:**

```
GET    /internal/facilities/{facilityId}/config
GET    /internal/equipment/{equipmentId}/status
POST   /internal/maintenance/create-incident
```

**Published Events:**

- `FacilityCreated`
- `FacilityConfigurationChanged`
- `MaintenanceScheduled`
- `EquipmentFailureDetected`

**Subscribed Events:**

- `StationStatusChanged` (from EV Charging)
- `SpaceStatusChanged` (from Parking Operations)

---

## Service APIs & Endpoints

### API Gateway Aggregation Examples

The API Gateway provides aggregated endpoints that combine data from multiple services:

#### Get Facility Overview

````
GET /api/v1/facilities/{facilityId}/overview

Response aggregates from:
- Parking Operations Service (space availability)
- EV Charging Service (charging station availability)
- Facility Management Service (operating hours, configuration)

{
  "facilityId": "FAC-001",
  "name": "Downtown Parking Center",
  "location": {...},
  "parkingAvailability": {
    "total": 500,
    "available": 127,
    "occupancyRate": 74.6
  },
  "evChargingAvailability": {
    "totalStations": 10,
    "totalEVSEs": 20,
    "availableConnectors": 8,
```"activeChargingSessions": 12
  },
  "operatingHours": {...},
  "pricing": {...}
}
````

#### Customer Dashboard

```
GET /api/v1/customers/{customerId}/dashboard

Response aggregates from:
- Customer Service (profile, loyalty)
- Parking Operations (active sessions)
- EV Charging (charging sessions)
- Payment Service (pending charges)

{
  "customer": {...},
  "activeParkingSession": {...},
  "activeChargingSession": {...},
  "loyaltyPoints": 1250,
  "pendingCharges": {...},
  "recentActivity": [...]
}
```

---

## Database Design

### Database Per Service Pattern

Each microservice owns its database and is the only service that can directly access it. This ensures:

- **Loose coupling:** Services don't share database schemas
- **Independent scaling:** Each database can be optimized for its service
- **Technology diversity:** Can use different database types per service
- **Resilience:** Database failure affects only one service

### Database Technologies by Service

| Service             | Database                 | Rationale                           |
| ------------------- | ------------------------ | ----------------------------------- |
| Parking Operations  | PostgreSQL               | ACID transactions, relational data  |
| EV Charging         | PostgreSQL + TimescaleDB | Time-series data for power usage    |
| Payment             | PostgreSQL               | Financial transactions require ACID |
| Customer            | MongoDB                  | Flexible schema for customer data   |
| Facility Management | PostgreSQL               | Relational configuration data       |

### Data Consistency Patterns

#### Saga Pattern for Distributed Transactions

**Example: Complete Parking-with-Charging Flow**

```
1. Customer checks out
   ↓
2. Parking Operations Service: End parking session
   ↓ Event: VehicleCheckedOut
   ↓
3. EV Charging Service: End charging session (if active)
   ↓ Event: ChargingSessionCompleted
   ↓
4. Payment Service: Calculate total and charge
   ↓ Event: PaymentCompleted
   ↓
5. Customer Service: Award loyalty points
   ↓ Event: LoyaltyPointsAwarded

If step 4 fails:
   ↓ Event: PaymentFailed
   ↓
Compensation: Revert parking session, hold charging session
```

#### CQRS for Read-Heavy Operations

**Parking Availability Query Service:**

- Separate read model optimized for availability queries
- Updated via events from Parking Operations Service
- Can be cached and served with low latency

---

## Architecture Diagrams

### Bounded Context Diagram

```
┌──────────────────────────────────────────────────────────────────────┐
│                     EASYPARKPLUS SYSTEM                              │
│                     Core Domain: Parking Space Management            │
└──────────────────────────────────────────────────────────────────────┘

┌────────────────────────┐         ┌────────────────────────┐
│  PARKING OPERATIONS    │         │    EV CHARGING         │
│     CONTEXT            │◄───────►│     CONTEXT            │
│  (Core Subdomain)      │ Shared  │  (Core Subdomain)      │
│                        │ Kernel  │                        │
│ - Space Management     │         │ - Station Management   │
│ - Session Tracking     │         │ - Charging Sessions    │
│ - Vehicle Check-in/out │         │ - Load Balancing       │
└───────────┬────────────┘         └──────────┬─────────────┘
            │                                 │
            │ ACL                             │ ACL
            │                                 │
            ▼                                 ▼
┌────────────────────────┐         ┌────────────────────────┐
│    PAYMENT             │         │   CUSTOMER             │
│    CONTEXT             │◄───────►│   MANAGEMENT           │
│  (Supporting)          │  ACL    │   CONTEXT              │
│                        │         │   (Supporting)         │
│ - Transaction Proc.    │         │ - Profiles             │
│ - Billing              │         │ - Reservations         │
│ - Invoicing            │         │ - Loyalty              │
└────────────────────────┘         └────────────────────────┘
            ▲                                 │
            │ Conformist                      │ ACL
            │                                 ▼
            │                      ┌────────────────────────┐
            │                      │   FACILITY             │
            └──────────────────────┤   MANAGEMENT           │
                                   │   CONTEXT              │
                                   │   (Supporting)         │
                                   │                        │
                                   │ - Config               │
                                   │ - Maintenance          │
                                   │ - Equipment            │
                                   └────────────────────────┘


Legend:
 ◄─────► : Partnership (mutual dependency)
 ──ACL──> : Anti-Corruption Layer (translation)
 ─Shared─ : Shared Kernel (shared code)
Conformist: Downstream conforms to upstream
```

### Microservices Architecture Diagram with Data Flow

```
                            ┌──────────────┐
                            │ API GATEWAY  │
                            │   (Kong/     │
                            │  Ambassador) │
                            └──────┬───────┘
                                   │
        ┌──────────────────────────┼──────────────────────────┐
        │                          │                          │
        ▼                          ▼                          ▼
┌───────────────┐          ┌───────────────┐        ┌───────────────┐
│   PARKING     │          │  EV CHARGING  │        │   PAYMENT     │
│  OPERATIONS   │          │    SERVICE    │        │   SERVICE     │
│   SERVICE     │          │               │        │               │
│               │          │               │        │               │
│ ┌───────────┐ │          │ ┌───────────┐ │        │ ┌───────────┐ │
│ │PostgreSQL │ │          │ │PostgreSQL │ │        │ │PostgreSQL │ │
│ │    DB     │ │          │ │+ Time     │ │        │ │    DB     │ │
│ │           │ │          │ │  Series   │ │        │ │           │ │
│ └───────────┘ │          │ └───────────┘ │        │ └───────────┘ │
└───────┬───────┘          └───────┬───────┘        └───────┬───────┘
        │                          │                        │
        └──────────────────────────┼────────────────────────┘
                                   │
                                   ▼
┌──────────────────────────────────────────────────────────────────┐
│                     EVENT BUS (Kafka)                             │
│  Topics:                                                          │
│  - parking.events (check-in, check-out, space-changed)           │
│  - charging.events (session-start, session-end, battery-full)    │
│  - payment.events (authorized, completed, failed)                │
│  - customer.events (registered, reservation-created)             │
└──────────────────────────┬───────────────────────────────────────┘
                           │
        ┌──────────────────┼──────────────────┐
        │                  │                  │
        ▼                  ▼                  ▼
┌───────────────┐  ┌───────────────┐  ┌───────────────┐
│   CUSTOMER    │  │   FACILITY    │  │  NOTIFICATION │
│   SERVICE     │  │  MANAGEMENT   │  │   SERVICE     │
│               │  │   SERVICE     │  │  (Generic)    │
│ ┌───────────┐ │  │ ┌───────────┐ │  │               │
│ │  MongoDB  │ │  │ │PostgreSQL │ │  │  (Twilio/     │
│ │    DB     │ │  │ │    DB     │ │  │  SendGrid)    │
│ └───────────┘ │  │ └───────────┘ │  │               │
└───────────────┘  └───────────────┘  └───────────────┘


Infrastructure Services (Horizontal):
─────────────────────────────────────
┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐
│ Identity │ │ Service  │ │ Logging  │ │Analytics │
│ (Auth0)  │ │Discovery │ │  (ELK)   │ │(Grafana) │
└──────────┘ └──────────┘ └──────────┘ └──────────┘
```

---

## Cross-Cutting Concerns

### 1. Authentication & Authorization

**Pattern:** JWT tokens issued by centralized Identity Provider

```
User Login Flow:
1. Client sends credentials to API Gateway
2. Gateway forwards to Auth0/Identity Service
3. Identity Service validates and issues JWT token
4. Client includes JWT in subsequent requests
5. Each service validates JWT independently (stateless)

Service-to-Service Auth:
- mTLS (mutual TLS) for service-to-service communication
- API keys for trusted internal services
```

### 2. Service Discovery

**Tool:** Consul / Eureka / Kubernetes DNS

```
Service Registration:
- Each service instance registers on startup
- Health checks ensure only healthy instances are discoverable
- API Gateway queries service registry for routing

Benefits:
- Dynamic scaling
- Automatic failover
- Load balancing
```

### 3. Resilience Patterns

**Circuit Breaker Pattern:**

```
States:
- Closed: Requests pass through normally
- Open: Fast-fail, return cached/default response
- Half-Open: Test if service recovered

Example: If Payment Service fails 5 times in 10 seconds,
circuit opens and returns "Payment temporarily unavailable"
```

**Retry with Exponential Backoff:**

```
Attempt 1: Immediate
Attempt 2: Wait 100ms
Attempt 3: Wait 200ms
Attempt 4: Wait 400ms
Max attempts: 5
```

**Bulkhead Pattern:**

```
Isolate thread pools per dependency:
- Parking Operations: 20 threads
- EV Charging: 15 threads
- Payment: 10 threads

Prevents cascading failures
```

### 4. Monitoring & Observability

**Distributed Tracing:**

- Tool: Jaeger / Zipkin
- Trace requests across service boundaries
- Identify bottlenecks and failures

**Metrics:**

- Tool: Prometheus + Grafana
- Service health, request rates, error rates
- Business metrics (occupancy, revenue)

**Logging:**

- Tool: ELK Stack (Elasticsearch, Logstash, Kibana)
- Centralized logging
- Structured logs with correlation IDs

---

## Deployment Architecture

### Containerization & Orchestration

**Container:** Docker
**Orchestration:** Kubernetes

```
Kubernetes Cluster:

┌─────────────────────────────────────────────────────────┐
│                   Kubernetes Cluster                    │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  Namespace: parking-ops                                 │
│  ├─ Deployment: parking-ops-service (3 replicas)       │
│  ├─ Service: parking-ops-svc (LoadBalancer)            │
│  └─ StatefulSet: postgres-parking-ops (1 replica)      │
│                                                         │
│  Namespace: ev-charging                                 │
│  ├─ Deployment: ev-charging-service (3 replicas)       │
│  ├─ Service: ev-charging-svc (LoadBalancer)            │
│  └─ StatefulSet: postgres-ev-charging (1 replica)      │
│                                                         │
│  Namespace: payment                                     │
│  ├─ Deployment: payment-service (5 replicas)           │
│  ├─ Service: payment-svc (LoadBalancer)                │
│  └─ StatefulSet: postgres-payment (1 replica)          │
│                                                         │
│  Namespace: customer                                    │
│  ├─ Deployment: customer-service (2 replicas)          │
│  ├─ Service: customer-svc (LoadBalancer)               │
│  └─ StatefulSet: mongodb-customer (1 replica)          │
│                                                         │
│  Namespace: facility-mgmt                               │
│  ├─ Deployment: facility-service (2 replicas)          │
│  ├─ Service: facility-svc (LoadBalancer)               │
│  └─ StatefulSet: postgres-facility (1 replica)         │
│                                                         │
│  Namespace: infrastructure                              │
│  ├─ Deployment: api-gateway (3 replicas)               │
│  ├─ Deployment: kafka (3 replicas)                     │
│  ├─ Deployment: redis (3 replicas)                     │
│  └─ Deployment: prometheus + grafana                   │
└─────────────────────────────────────────────────────────┘
```

### CI/CD Pipeline

```
Code Push (Git) → GitHub Actions / Jenkins
    ↓
Run Tests (Unit, Integration)
    ↓
Build Docker Image
    ↓
Push to Container Registry (DockerHub/ECR)
    ↓
Deploy to Staging (Kubernetes)
    ↓
Run E2E Tests
    ↓
Manual Approval
    ↓
Deploy to Production (Blue-Green Deployment)
    ↓
Monitor & Rollback if needed
```

---
