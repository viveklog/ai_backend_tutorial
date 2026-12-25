# EventHub – Event Ticketing API

## Project Description

EventHub is a REST API built using Django REST Framework for managing events and ticket reservations.

## Features

- Create, view, update, and delete events.
- View events with status and venue filters.
- Create reservations for events.
- Check seat availability before confirming reservations.
- Cancel reservations and restore available seats.
- Filter reservations by event ID.
- Validate reservation details and event availability.
- Log incoming HTTP requests and response times.

## Technologies Used

- Python
- Django
- Django REST Framework
- SQLite
- Postman

## Installation and Setup

1. Clone or download the project.
2. Navigate to the project directory.
3. Activate the virtual environment.
4. Install dependencies:

```bash
pip install -r requirements.txt
```

5. Apply database migrations:

```bash
python manage.py migrate
```

6. Start the development server:

```bash
python manage.py runserver
```

## API Endpoints

| Method                  | Endpoint                         | Description                  |
| ----------------------- | -------------------------------- | ---------------------------- |
| GET, POST               | `/api/events/`                   | List and create events       |
| GET, PUT, PATCH, DELETE | `/api/events/{id}/`              | Manage an event              |
| GET, POST               | `/api/reservations/`             | List and create reservations |
| GET, PUT, PATCH, DELETE | `/api/reservations/{id}/`        | Manage a reservation         |
| POST                    | `/api/reservations/{id}/cancel/` | Cancel a reservation         |

## Filtering

- `/api/events/?status=upcoming`
- `/api/events/?venue=Bangalore`
- `/api/reservations/?event_id=1`

## Design Decision

I implemented seat deduction inside the `ReservationSerializer.create()` method. This keeps reservation creation and seat availability updates together in one place. When a reservation is created, the event's available seat count is reduced by the number of seats reserved.

When a reservation is cancelled, the seats are restored to the event.
