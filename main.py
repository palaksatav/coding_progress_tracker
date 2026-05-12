import psycopg2

conn = psycopg2.connect(
    host="localhost",
    database="coding_tracker",
    user="postgres",
    password="your_password"
)
cursor = conn.cursor()

def add_problem():
    problem_name = input("Enter the problem name:")
    platform = input("Enter the platform:")
    difficulty = input("Enter the difficulty:")
    topic = input("Enter the topic:")
    date_solved = input("Enter the date solved (YYYY-MM-DD):")

    cursor.execute('''
        INSERT INTO problems (problem_name, platform, difficulty, topic, date_solved)
        VALUES (%s, %s, %s, %s, %s)
    ''', (problem_name, platform, difficulty, topic, date_solved))

    conn.commit()
    print("Problem added successfully!")

def view_problems():
    cursor.execute('select * from problems')
    rows = cursor.fetchall()

    print("\n---solved problems---")
    for row in rows:
        print(f"""
    ID: {row[0]},
    Problem Name: {row[1]},
    Platform: {row[2]},
    Difficulty: {row[3]},
    Topic: {row[4]},
    Date Solved: {row[5]}
    """)

    cursor.execute('select count(*) from problems')
    count = cursor.fetchone()[0]
    print(f"\nTotal solved problems: {count}")

    cursor.execute("""
    select difficulty, count(*)
    from problems
    group by difficulty
    """)

    stats = cursor.fetchall()
    print("\n---Difficulty Statistics---")
    for stat in stats:
        print(f"{stat[0]}: {stat[1]}")


while True:
    print("\n=== Coding Problem Tracker ===")
    print("1. Add a solved problem")
    print("2. View solved problems")
    print("3. Exit")

    choice = input("Enter your choice (1-3): ")

    if choice == "1":
        add_problem()
    elif choice == "2":
        view_problems()
    elif choice == "3":
        break
    else:
        print("Invalid choice. Please try again.")

cursor.close()
conn.close()