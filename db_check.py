from psycopg.rows import dict_row
from database import get_connection

def get_user_workouts_from_db(user_id: int):
    with get_connection() as connection:
        with connection.cursor(row_factory=dict_row) as cursor:
            cursor.execute("""
        SELECT id, user_id, exercise, weight, reps
        FROM workouts
        WHERE user_id = %s
        ORDER BY id;
        """,
        (user_id,),)

            return cursor.fetchall()

def get_workout_from_db(workout_id: int):
    with get_connection() as connection:
        with connection.cursor(row_factory=dict_row) as cursor:
            cursor.execute("""
        SELECT id, user_id, exercise, weight, reps
        FROM workouts
        WHERE id = %s
        """, (workout_id,),)

            return cursor.fetchone()


if __name__ == "__main__":
    print(get_user_workouts_from_db(1))
    print(get_workout_from_db(100))
    print(get_workout_from_db(999))