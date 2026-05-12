import psycopg2

conn = psycopg2.connect(
    host="localhost",
    database="coding_tracker",
    user="postgres",
    password="postgres123"
)
cursor = conn.cursor()

cursor.execute('''
create table if not exists problems(
    id serial primary key,
    problem_name varchar(255)not null,
    platform varchar(100),
    difficulty varchar(50),
    topic varchar(100),
    date_solved date
)
''')

conn.commit()

cursor.close()
conn.close()

print("table created successfully!")
