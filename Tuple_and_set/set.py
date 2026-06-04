def common_skills(skills1, skills2):
    if not isinstance(skills1, set) or not isinstance(skills2, set):
        print("Invalid input")
        return

    common = skills1 & skills2

    print("Common Skills:", common)

skill_set1 = {"Python", "SQL", "Java"}
skill_set2 = {"Python", "HTML", "SQL"}

common_skills(skill_set1, skill_set2)