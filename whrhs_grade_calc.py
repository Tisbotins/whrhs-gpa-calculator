# WHRHS GPA Calculator

QUALITY_POINTS = {
    "nonweighted": [
        (95, 100, 4.00), (90, 94, 3.75), (87, 89, 3.50),
        (83, 86, 3.25), (80, 82, 3.00), (77, 79, 2.75),
        (73, 76, 2.50), (70, 72, 2.25), (67, 69, 1.75),
        (64, 66, 1.50), (60, 62, 1.25), (0, 59, 0.00)
    ],
    "cp": [
        (95, 100, 4.50), (90, 94, 4.22), (87, 89, 3.94),
        (83, 86, 3.66), (80, 82, 3.38), (77, 79, 3.09),
        (73, 76, 2.81), (70, 72, 2.53), (67, 69, 1.97),
        (64, 66, 1.69), (60, 62, 1.41), (0, 59, 0.00)
    ],
    "a": [
        (95, 100, 4.90), (90, 94, 4.59), (87, 89, 4.29),
        (83, 86, 3.98), (80, 82, 3.68), (77, 79, 3.37),
        (73, 76, 3.06), (70, 72, 2.76), (67, 69, 2.14),
        (64, 66, 1.84), (60, 62, 1.53), (0, 59, 0.00)
    ],
    "ap/honors": [
        (95, 100, 5.30), (90, 94, 4.91), (87, 89, 4.64),
        (83, 86, 4.31), (80, 82, 3.98), (77, 79, 3.64),
        (73, 76, 3.31), (70, 72, 2.98), (67, 69, 2.32),
        (64, 66, 1.99), (60, 62, 1.66), (0, 59, 0.00)
    ]
}


def normalize_level(level):
    level = level.strip().lower()

    if level in ["nw", "nonweighted", "non-weighted", "regular"]:
        return "nonweighted"
    if level in ["cp", "college prep", "unleveled"]:
        return "cp"
    if level in ["a", "a level", "a-level"]:
        return "a"
    if level in ["ap", "h", "honors", "ap/honors", "honors/ap"]:
        return "ap/honors"

    raise ValueError("Invalid level. Use NonWeighted, CP, A, Honors, or AP.")


def get_quality_points(grade, level):
    level = normalize_level(level)

    for low, high, points in QUALITY_POINTS[level]:
        if low <= grade <= high:
            return points

    return 0.0


def get_float(prompt, min_value=None, max_value=None):
    while True:
        try:
            value = float(input(prompt))

            if min_value is not None and value < min_value:
                print(f"Error: value must be at least {min_value}. Try again.\n")
                continue

            if max_value is not None and value > max_value:
                print(f"Error: value must be at most {max_value}. Try again.\n")
                continue

            return value

        except ValueError:
            print("Error: please enter a valid number.\n")


def get_level(prompt):
    while True:
        try:
            level = input(prompt)
            normalize_level(level)
            return level

        except ValueError as error:
            print(f"Error: {error}\n")


def calculate_gpa(courses):
    total_credits = 0
    total_quality_points = 0

    for course in courses:
        points = get_quality_points(course["grade"], course["level"])
        total_quality_points += points * course["credits"]
        total_credits += course["credits"]

    if total_credits == 0:
        return 0

    return total_quality_points / total_credits


def print_course_summary(courses):
    print("\nCourse Summary")
    print("-" * 95)
    print(
        f"{'Course':<30}"
        f"{'Credits':<10}"
        f"{'Grade':<10}"
        f"{'Level':<15}"
        f"{'QP':<10}"
        f"{'Contribution':<10}"
    )
    print("-" * 95)

    for course in courses:
        points = get_quality_points(course["grade"], course["level"])
        contribution = points * course["credits"]

        print(
            f"{course['name']:<30}"
            f"{course['credits']:<10.2f}"
            f"{course['grade']:<10.2f}"
            f"{course['level']:<15}"
            f"{points:<10.2f}"
            f"{contribution:<10.2f}"
        )

    print("-" * 95)


def main():
    courses = []

    print("WHRHS GPA Calculator")
    print("Levels: NonWeighted, CP, A, Honors, AP")
    print("Type 'done' as the course name when finished.\n")

    while True:
        name = input("Course name: ").strip()

        if name.lower() == "done":
            break

        if name == "":
            print("Error: course name cannot be blank.\n")
            continue

        credits = get_float("Credits: ", min_value=0)
        grade = get_float("Numeric grade: ", min_value=0, max_value=100)
        level = get_level("Course level: ")

        courses.append({
            "name": name,
            "credits": credits,
            "grade": grade,
            "level": level
        })

        print("Course added.\n")

    if len(courses) == 0:
        print("No courses entered.")
        return

    print_course_summary(courses)

    gpa = calculate_gpa(courses)

    print("\nFinal GPA")
    print("---------")
    print(f"GPA: {gpa:.4f}")


if __name__ == "__main__":
    main()