from random import randint

def generate_unique_id(data: list[dict]) -> int:
    lst_id = []
    for user in data:
        lst_id.append(user.get("id"))
    new_id = randint(1, 1000000)
    while new_id in lst_id:
        new_id = randint(1, 1000000)
    return new_id

def add_new_user(data: list[dict])-> dict:
    return {
        "id": generate_unique_id(data),
        "name": input("Enter name: ").strip().lower() or None,
        "surname":input("Enter surname: ").strip().lower() or None,
        "date of birth":input("date of birth: ").strip().lower() or None,
        "grades mathematics": [],
        "grades polish": [], 
        "grades english":[]        
    }
    
def add_or_remove_grades(data: list[dict])->None: 
    id = int(input("Enter user id: "))
    user = find_user_by_id(data, id)
    
    if user:
        lesson = input("Enter lesson: ").strip().lower()
        if lesson in ["mathematics", "polish", "english"]:
            action = input("Do you want to add or remove grade? (a/r): ").strip().lower()
            if action == "a":
                grade = int(input("Enter grade to add: "))
                user[f"grades {lesson}"].append(grade)
            elif action == "r":
                grade = int(input("Enter grade to remove: "))
                if grade in user[f"grades {lesson}"]:
                    user[f"grades {lesson}"].remove(grade)
                else:
                    print("Grade not found.")
            else:
                print("Invalid action.")
        else:
            print("Invalid lesson.")
    else:
        print("User not found.")

def find_user_by_id(data: list[dict], user_id: int) -> dict | None:
    for user in data:
        if user.get("id") == user_id:
            return user
    return None

# Return a list of all users whose name matches the given value. Think about case handling and empty names.
def find_users_by_name(data: list[dict], name: str) -> list[dict]:
    if not name:
        return []
    matching_users = []
    for user in data:
        name = name.strip().lower()
        if user.get("name", "").strip().lower() == name:
            matching_users.append(user)
    return matching_users

def delete_user_by_id(data: list[dict], user_id: int) -> bool:
    for i, user in enumerate(data):
        if user.get("id") == user_id:
            del data[i]
            return True
    return False
#Change the name of a chosen user. Return information about whether the update succeeded.
def update_user_name(data: list[dict], user_id: int, new_name: str) -> bool:
    for user in data:
        if user.get("id") == user_id:
            user["name"] = new_name.strip().lower()
            return True
    return False

def update_user_surname(data: list[dict], user_id: int, new_surname: str) -> bool:
    for user in data:
        if user.get("id") == user_id:
            user["surname"] = new_surname.strip().lower()
            return True
    return False

def update_user_birth_date(data: list[dict], user_id: int, new_birth_date: str) -> bool:
    for user in data:
        if user.get("id") == user_id:
            user["date of birth"] = new_birth_date.strip().lower()
            return True
    return False

def is_name_taken(data: list[dict], name: str, surname: str) -> bool:
    for user in data:
        if user.get("name", "").strip().lower() == name.strip().lower() and user.get("surname", "").strip().lower() == surname.strip().lower():
            return True
    return False

def show_one_user(user: dict) -> None:
    print("==="*20)
    for k,v in user.items():
        print(f"{k} ----- {v}")

def count_all_users(data: list[dict]) -> int:
    return len(data)

def count_users_with_missing_name(data: list[dict]) -> int:
    count = 0
    for user in data:
        if not user.get("name"):
            count += 1
    return count

def average_math_for_user(user: dict) -> float | None:
    grades = user.get("grades mathematics", [])
    if grades:
        return sum(grades) / len(grades)
    return None

def average_polish_for_user(user: dict) -> float | None:
    grades = user.get("grades polish", [])
    if grades:
        return sum(grades) / len(grades)
    return None

def average_english_for_user(user: dict) -> float | None:
    grades = user.get("grades english", [])
    if grades:
        return sum(grades) / len(grades)
    return None

def overall_average_for_user(user: dict) -> float | None:
    math_avg = average_math_for_user(user)
    polish_avg = average_polish_for_user(user)
    english_avg = average_english_for_user(user)
    
    averages = [avg for avg in [math_avg, polish_avg, english_avg] if avg is not None]
    
    if averages:
        return sum(averages) / len(averages)
    return None

def best_student_in_subject(data: list[dict], subject: str) -> dict | None:
    best_user = None
    best_average = -1
    
    for user in data:
        if subject == "mathematics":
            avg = average_math_for_user(user)
        elif subject == "polish":
            avg = average_polish_for_user(user)
        elif subject == "english":
            avg = average_english_for_user(user)
        else:
            print("Invalid subject.")
            return None
        
        if avg is not None and avg > best_average:
            best_average = avg
            best_user = user
            
    return best_user

def subject_average_for_all_users(data: list[dict], subject: str) -> float | None:
    total = 0
    count = 0
    
    for user in data:
        if subject == "mathematics":
            avg = average_math_for_user(user)
        elif subject == "polish":
            avg = average_polish_for_user(user)
        elif subject == "english":
            avg = average_english_for_user(user)
        else:
            print("Invalid subject.")
            return None
        
        if avg is not None:
            total += avg
            count += 1
            
    if count > 0:
        return total / count
    return None
