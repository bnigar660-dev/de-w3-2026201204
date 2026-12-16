```mermaid
erDiagram
    dim_date   ||--o{ fact_loan : "date_key"
    dim_person ||--o{ fact_loan : "person_key"
    dim_item   ||--o{ fact_loan : "item_key"
    dim_branch ||--o{ fact_loan : "branch_key"

    fact_loan {
        int loan_key PK
        int date_key FK
        int person_key FK
        int item_key FK
        int branch_key FK
        int quantity
    }
    dim_date {
        int date_key PK
        date full_date
        int year
        int month
        int day
        int weekday
    }
    dim_person {
        int person_key PK
        int person_id
        string name
        string branch
        string plan
        date valid_from
        date valid_to
        boolean is_current
    }
    dim_item {
        int item_key PK
        int item_id
        string title
        string category
        decimal price
    }
    dim_branch {
        int branch_key PK
        string branch_name
    }
```