# ER diagram (draft)

```mermaid
erDiagram
    TRIP ||--o{ ITINERARY : has
    ITINERARY ||--o{ LEG : contains

    TRIP {
        int id PK
        string origin_name
        string destination_name
        float origin_lat "nullable"
        float origin_lon "nullable"
        float destination_lat "nullable"
        float destination_lon "nullable"
        float distance_km "nullable"
        int budget_inr
        datetime depart_after
        datetime deadline
        datetime created_at
    }

    ITINERARY {
        int id PK
        int trip_id FK
    }

    LEG {
        int id PK
        int itinerary_id FK
        int sequence
        string segment
        string mode
        string from_place
        string to_place
        datetime depart_at
        datetime arrive_at
        int cost_inr
        string service_name "nullable"
    }
```