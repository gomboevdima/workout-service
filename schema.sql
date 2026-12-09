CREATE TABLE users (
    id INTEGER PRIMARY KEY,
    name text NOT NULL
);

CREATE TABLE workouts (
    id INTEGER PRIMARY KEY,
    user_id INTEGER NOT NULL,
    exercise text NOT NULL,
    weight INTEGER NOT NULL,
    reps INTEGER NOT NULL
);

ALTER TABLE workouts
ADD CONSTRAINT workouts_weight_positive
CHECK ( weight > 0 );

ALTER TABLE workouts
ADD CONSTRAINT workouts_reps_positive
CHECK ( reps > 0 );

ALTER TABLE workouts
ADD CONSTRAINT workouts_user_id_fkey
FOREIGN KEY ( user_id ) REFERENCES users( id );

CREATE INDEX workouts_user_id_idx
ON workouts ( user_id );