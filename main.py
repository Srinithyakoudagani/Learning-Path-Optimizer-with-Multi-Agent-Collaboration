
from safety.ethical_guardrail import check_ethical_safety

from workflow import run_learning_workflow

from agents.skill_mapping_agent import display_skill_report
from agents.resource_search_agent import display_resource_report
from agents.learning_path_agent import display_learning_path


def get_student_profile():
    print("\n========== STUDENT PROFILE ==========")

    # Get career goal
    career_goal = input(
        "\nEnter your career goal (e.g., AI Engineer): "
    ).strip()

    while not career_goal:
        print("Career goal cannot be empty.")
        career_goal = input("Enter your career goal: ").strip()

    # Get experience level
    experience_level = input(
        "Enter your experience level (Beginner/Intermediate/Advanced): "
    ).strip()

    while experience_level.lower() not in [
        "beginner", "intermediate", "advanced"
    ]:
        print("Please enter Beginner, Intermediate, or Advanced.")
        experience_level = input(
            "Enter your experience level: "
        ).strip()

    # Get existing skills
    skills_input = input(
        "Enter your existing skills separated by commas "
        "(e.g., Python, SQL): "
    ).strip()

    existing_skills = [
        skill.strip()
        for skill in skills_input.split(",")
        if skill.strip()
    ]

    # Get weekly study hours
    while True:
        try:
            weekly_hours = float(
                input(
                    "How many hours can you study per week? (e.g., 10): "
                )
            )

            if weekly_hours <= 0:
                print("Please enter a number greater than zero.")
                continue

            study_time = f"{weekly_hours:g} hours per week"
            break

        except ValueError:
            print("Please enter a valid number.")

    return {
        "career_goal": career_goal,
        "experience_level": experience_level.title(),
        "existing_skills": existing_skills,
        "study_time": study_time
    }


def main():
    print("\n======================================")
    print("       LEARNING PATH OPTIMIZER")
    print("       MULTI-AGENT AI SYSTEM")
    print("======================================")

    # Collect student information
    student_profile = get_student_profile()

    # Ethical safety validation
    print("\n========== ETHICAL SAFETY CHECK ==========")

    is_safe, safety_message = check_ethical_safety(
        student_profile["career_goal"],
        student_profile["existing_skills"]
    )

    print(safety_message)

    # Stop execution if the request is unsafe
    if not is_safe:
        print(
            "\nRequest blocked. A learning roadmap "
            "cannot be generated."
        )
        return

    print("\n========== YOUR PROFILE ==========")
    print(f"Career Goal: {student_profile['career_goal']}")
    print(f"Experience Level: {student_profile['experience_level']}")
    print(f"Existing Skills: {student_profile['existing_skills']}")
    print(f"Study Time: {student_profile['study_time']}")

    # Run multi-agent workflow only after safety validation
    result = run_learning_workflow(student_profile)

    # Display agent reports
    display_skill_report(result["skill_result"])
    display_resource_report(result["resources"])
    display_learning_path(result["learning_path"])


if __name__ == "__main__":
    main()
