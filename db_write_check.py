import psycopg
from psycopg.rows import dict_row
from psycopg.errors import UniqueViolation, CheckViolation, ForeignKeyViolation

def create_workout_in_db(workout: dict):
    with psycopg.connect(dbname="workout_service_schema_check", host="/tmp") as connection:
        with connection.cursor(row_factory=dict_row) as cursor:
            cursor.execute("""
        INSERT INTO workouts (id, user_id, exercise, weight, reps)
        VALUES (%s, %s, %s, %s, %s)
        RETURNING id, user_id, exercise, weight, reps;
        """, (workout["id"], workout["user_id"], workout["exercise"], workout["weight"], workout["reps"],),)
            return cursor.fetchone()


if __name__ == "__main__":
    workout = {
        "id": 102,
        "user_id": 999,
        "exercise": "squat",
        "weight": 80,
        "reps": 8,
    }

    try:
        created_workout = create_workout_in_db(workout)
    except UniqueViolation:
        print("Workout id already exists")
    except CheckViolation:
        print("Workout violates a check constraint")
    except ForeignKeyViolation:
        print("User not found")
    else:
        print(created_workout)