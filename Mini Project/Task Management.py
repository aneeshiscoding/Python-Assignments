import sqlite3
con = sqlite3.connect("task_management.db", timeout=4)

c=con.cursor()
con.execute("PRAGMA foreign_keys = ON;")


c.execute("""
    CREATE TABLE IF NOT EXISTS users(
    user_id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL,
    role TEXT NOT NULL CHECK(role IN('admin', 'user'))
    );
""")

c.execute("""
    CREATE TABLE IF NOT EXISTS tasks(
    task_id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL, 
    assigned_to INTEGER NOT NULL,
    created_by INTEGER NOT NULL,
    due_date TEXT NOT NULL,
    status TEXT DEFAULT 'pending' CHECK(status IN('pending', 'in progress', 'completed')),
    FOREIGN KEY (assigned_to) REFERENCES users(user_id),
    FOREIGN KEY (created_by) REFERENCES users(user_id)
    );
""")

con.commit()




def reg():
    username = input("Enter Username: ").strip()
    password = input("Enter Password: ").strip()
    role = "user"

    try:
        c.execute("INSERT INTO users (username, password, role) VALUES (?, ?, ?)", (username, password, role))

        con.commit()

        print("\nUser Successfully Registered!")
        print("Username: ", username)
        print("Role: ", role)
    
    except sqlite3.IntegrityError:
        con.rollback()
        print("\nUser Exists")
# reg()

def login():
    print("\n========== LOGIN ==========")
    username=input("Enter Username: ").strip()
    password=input("Enter Password: ").strip()

    c.execute("""
        SELECT user_id, username, password, role FROM users
        WHERE username = ?
        """, (username,),
    )

    user = c.fetchone()

    if user is None:
        print("\nUsername Not Found!")
        return None
    
    if password == user[2]:
        print("\nLogin Successful")
        print("Welcome", user[1])
        print("User_ID: ", user[0])
        print("Role:", user[3])
        return user[0], user[1], user[3]

    print("\nIncorrect Password")
    return None
    

def view_users():
    print("\n========== REGISTERED USERS ==========")

    c.execute("""
        SELECT user_id, username, role
        FROM users
        ORDER BY user_id
    """)

    users = c.fetchall()
    if not users:
        print("\nNo Users Found!")
        return

    for user_id, username, role in users:
        print(f"ID: {user_id} | Username: {username} | Role: {role}")

def setup_admin():
    c.execute("SELECT COUNT(*) FROM users WHERE role = 'admin'")
    admin_count = c.fetchone()[0]

    if admin_count == 0:
        print("\n===== ADMIN REGISTRATION =====")
        print("No Admin Exists! Create Account!")

        username = input("Enter Admin Username: ").strip()
        password = input("Enter Admin Password: ").strip()

        try:
            c.execute("""
                INSERT INTO users (username, password, role)
                VALUES (?, ?, ?)
            """, (username, password, "admin"))
            
            con.commit()
            print("Admin Account Created!")

        except sqlite3.IntegrityError:
            con.rollback()
            print("Username Already Exists!")

def view_tasks():
    print("\n===== ALL TASKS! =====")

    c.execute("""
        SELECT task_id, title, assigned_to, created_by, due_date, status
        FROM tasks
        ORDER BY task_id
    """)
    tasks = c.fetchall()

    if not tasks:
        print("\nNo tasks found")
        return
    for task_id, title, assigned_to, created_by, due_date, status in tasks:
        print(f"\nTask ID: {task_id}")
        print(f"Title: {title}")
        print(f"Assigned to: {assigned_to}")
        print(f"Created by: {created_by}")
        print(f"Due Date: {due_date}")
        print(f"Status: {status}")




# main()


def create_task(user_id):
    print("\n===== CREATE TASK =====")

    title = input("Task Title: ").strip()
    if not title:
        print("\nThis field cannot be empty")
        return
    c.execute("""
        SELECT user_id, username
        FROM users
        WHERE role = 'user'
        ORDER BY user_id
    """)
    users = c.fetchall()

    if not users:
        print("\nNo registered users available!")
        return

    for admin_id, username in users:
        print(f"ID: {admin_id} | Username: {username}")

    try:
        assigned_to = int(input("\nEnter User ID to assign task: "))
    except ValueError:
        print("\nPlease enter a valid numeric User ID!")
        return

    c.execute("""
        SELECT user_id
        FROM users
        WHERE user_id = ? AND role = 'user'
    """, (assigned_to,))

    selected_user = c.fetchone()

    if selected_user is None:
        print("\nInvalid User ID!")
        return

    due_date = input("Enter Due Date (DD-MM-YYYY): ").strip()

    if not due_date:
        print("\nDue Date cannot be empty!")
        return

    c.execute("""
        INSERT INTO tasks
        (title, assigned_to, created_by, due_date)
        VALUES (?, ?, ?, ?)
    """, (title, assigned_to, user_id, due_date))

    con.commit()

    print("\nTask Successfully Created!")
    print("Task ID:", c.lastrowid)
    print("Title:", title)
    print("Assigned User ID:", assigned_to)
    print("Created By:", user_id)
    print("Due Date:", due_date)
    print("Status: pending")

def edit_tasks(user_id):
    view_tasks()

    try: 
        task_id = int(input("\nWhich Task to Edit: "))
    except ValueError:
        print("\nInvalid Task_id")
        return
    c.execute("""
        SELECT title, assigned_to, due_date
        FROM tasks
        WHERE task_id = ?
    """, (task_id,))

    task = c.fetchone()
    if task is None:
        print("\nTask not Exist")
        return
    print("\nCurrent Task Details:")
    print("Title:", task[0])
    print("Assigned User ID:", task[1])
    print("Due Date:", task[2])

    new_title = input("\nEnter New Title: ").strip()

    if not new_title:
        new_title = task[0]


def delete_tasks(user_id):
    view_tasks()

    try:
        task_id = int(input("\nEnter task to delete"))
    except ValueError:
        print("\nInvalid input")
        return
    

def manage_tasks(user_id):
    while True:
        print("\n===== MANAGE TASKS =====")
        print("1. Create Tasks")
        print("2. Manage Tasks")
        print("3. Delete Tasks")
        print("4. Exit")

        choice = input("Enter your choice: ")
        if choice == "1":
            create_task(user_id)

        elif choice == "2":
            edit_tasks(user_id)

        elif choice == "3":
            delete_tasks(user_id)

        elif choice == "4":
            break

        else:
            print("\nInvalid Choice!")



def user_tasks(user_id):
    print("\n===== USER TAKSS =====")

    c.execute("""
        SELECT task_id, title, due_date, status
        FROM tasks
        WHERE assigned_to = ?
        ORDER BY task_id
""", (user_id,))

    tasks = c.fetchall()

    if not tasks:
        print("\nNo Tasks assigned to u")
        return
    for task_id, title, due_date, status in tasks:
        print("\nTask ID: ", task_id)
        print("Title: ", title)
        print("Due Date: ", due_date)
        print("Status: ", status)

def update_status(user_id):
    user_tasks(user_id)

    try:
        task_id = int(input("Enter Task ID to udpate"))
    except ValueError:
        print("\nInvalid Task")
        return

    c.execute("""
        SELECT status
        FROM tasks
        WHERE task_id = ? AND assigned_to = ?
    """, (task_id, user_id))

    task = c.fetchone()

    if task is None:
        print("\nTask Not Found!")
        return

    print("\nCurrent Status:", task[0])

    print("\nSelect New Status:")
    print("1. Pending")
    print("2. In Progress")
    print("3. Completed")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        new_status = "pending"

    elif choice == "2":
        new_status = "in progress"

    elif choice == "3":
        new_status = "completed"

    else:
        print("\nInvalid Choice!")
        return

    c.execute("""
        UPDATE tasks
        SET status = ?
        WHERE task_id = ? AND assigned_to = ?
    """, (new_status, task_id, user_id))

    con.commit()

    print("\nTask Status Successfully Updated!")
    print("New Status:", new_status)

def admin_dashboard(user_id, username):

    while True:
        print("\n===== ADMIN DASHBOARD =====")
        print("Welcome!,", username)
        print("\n1. View All Users")
        print("2. View All Tasks!")
        print("3. Manage Tasks")
        print("4. Exity")

        choice = input("\nEnter your Choice: ")
        if choice == "1":
            view_users()
        
        elif choice == "2":
            view_tasks()
        
        elif choice == "3":
            manage_tasks(user_id)
        
        elif choice == "4":
            break

        else:
            print("\nInvalid Choice!!!")

def user_dashboard(user_id, username):

    while True:
        print("\n===== USER DASHBAORD =====")
        print("Welcom, ", username )
        print("1. View my Tasks")
        print("2. Update Task Status")
        print("3. Exit")

        choice=input("Enter Your Choice: ")

        if choice == "1":
            user_tasks(user_id)

        elif choice == "2":
            update_status(user_id)

        elif choice == "3":
            break

        else:
            print("Invalid Choice!")


def main():
    setup_admin()

    while True:
        print("\n===== MAIN MENU =====")
        print("1. Register")
        print("2. Login")
        print("3. Exit")

        choice = input("Enter your Choice: ")

        if choice == "1":
            reg()

        elif choice == "2":
            user = login()

            if user is not None:
                user_id, username, role = user

                if role == "admin":
                    admin_dashboard(user_id, username)

                elif role == "user":
                    user_dashboard(user_id, username)
        
        elif choice == "3":
            print("Bye")
            break
        else:
            print("Invalid Choice!")


main()

