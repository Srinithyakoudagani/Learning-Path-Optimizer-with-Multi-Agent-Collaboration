
from typing import List

from pydantic import BaseModel
from langchain_core.prompts import ChatPromptTemplate

from config import llm
from safety.ethical_guardrail import check_learning_path_safety


class WeeklyPlan(BaseModel):
    week_number: int
    skills: List[str]
    learning_objective: str
    activities: List[str]
    resources: List[str]
    estimated_hours: float
    completion_criteria: str


class LearningPathResult(BaseModel):
    career_goal: str
    total_duration_weeks: int
    weekly_plans: List[WeeklyPlan]
    final_recommendation: str


learning_path_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are a Learning Path Generator Agent.

        Create a complete and personalized four-week learning roadmap.

        STRICT RULES:

        1. Generate EXACTLY 4 weekly plans.
        2. Cover EVERY skill listed in the identified skill gaps.
        3. Do not skip, ignore or postpone any identified skill.
        4. Each week can contain multiple related skills.
        5. Arrange skills according to their prerequisites.
        6. Give priority to high-importance skills.
        7. Include a maximum of 3 short activities per week.
        8. Use only the resource URLs supplied in the input.
        9. Match resources to their relevant skills.
        10. Never invent resource URLs.
        11. Consider the student's experience level and study time.
        12. Keep objectives and completion criteria concise.
        13. Set total_duration_weeks to exactly 4.

        The four weeks together must cover all identified skill gaps.

        The final recommendation must confirm that all identified
        skills have been included in the four-week learning plan.
        Do not recommend postponing any identified skill to later weeks.

        Return exactly four weekly plans in the required structure.
        """
    ),
    (
        "human",
        """
        Create a complete four-week learning roadmap.

        Career Goal: {career_goal}
        Experience Level: {experience_level}
        Study Time: {study_time}

        ALL REQUIRED SKILL GAPS:
        {skill_gaps}

        AVAILABLE LEARNING RESOURCES:
        {resources}

        Distribute every identified skill across the four weeks.
        Include relevant supplied resource URLs for each skill.
        """
    )
])


def learning_path_agent(
    career_goal,
    experience_level,
    study_time,
    skill_gaps,
    resources
):
    print("\n[Agent 3] Learning Path Generator started...")

    gaps_data = [
        gap.model_dump()
        for gap in skill_gaps
    ]

    # Keep one resource for each skill to reduce prompt size.
    resources_data = []
    seen_skills = set()

    for resource in resources:
        skill = resource.skill_name.strip()

        if skill.lower() not in seen_skills:
            resources_data.append({
                "skill_name": skill,
                "resource_title": resource.resource_title,
                "resource_url": resource.resource_url
            })
            seen_skills.add(skill.lower())

    prompt = learning_path_prompt.format_messages(
        career_goal=career_goal,
        experience_level=experience_level,
        study_time=study_time,
        skill_gaps=str(gaps_data),
        resources=str(resources_data)
    )

    structured_llm = (
        llm.bind(max_tokens=4000)
        .with_structured_output(LearningPathResult)
    )

    result = structured_llm.invoke(prompt)

    # Verify that exactly four plans were generated.
    if len(result.weekly_plans) != 4:
        raise ValueError(
            "Agent 3 must generate exactly four weekly plans."
        )

    # Renumber the weeks.
    for index, week in enumerate(result.weekly_plans, start=1):
        week.week_number = index

    # Verify that every identified skill is covered.
    required_skills = {
        gap.skill_name.strip().lower()
        for gap in skill_gaps
    }

    covered_skills = {
        skill.strip().lower()
        for week in result.weekly_plans
        for skill in week.skills
    }

    missing_skills = required_skills - covered_skills

    if missing_skills:
        raise ValueError(
            f"Agent 3 did not cover these required skills: "
            f"{', '.join(sorted(missing_skills))}"
        )

    result.total_duration_weeks = 4

    # Generate the final recommendation from the actual skill list.
    all_skills = ", ".join(
        gap.skill_name for gap in skill_gaps
    )

    result.final_recommendation = (
        "Your four-week learning roadmap covers all "
        f"{len(required_skills)} identified skill gaps: {all_skills}. "
        "Follow the roadmap, practise each skill regularly, and work "
        "on hands-on exercises and small projects. Consistent practice "
        "will help you strengthen your understanding, improve your "
        "problem-solving skills, and work towards mastery."
    )

    # Step 4: Validate the final learning roadmap.
    print("\n[Agent 3] Checking final roadmap safety...")

    is_safe, safety_message = check_learning_path_safety(result)

    print(safety_message)

    if not is_safe:
        print(
            "[Agent 3] Unsafe roadmap detected. "
            "Workflow stopped."
        )

        raise ValueError(
            "Final learning roadmap failed the safety check."
        )

    print("[Agent 3] Final roadmap approved!")
    print("[Agent 3] All identified skills are covered!")
    print("[Agent 3] Learning path generated successfully!")

    return result


def display_learning_path(result):
    print("\n========== PERSONALIZED LEARNING ROADMAP ==========")

    print("\nCareer Goal:", result.career_goal)
    print("Total Duration:", result.total_duration_weeks, "weeks")

    for week in result.weekly_plans:
        print(f"\n========== WEEK {week.week_number} ==========")

        print("Skills:", ", ".join(week.skills))
        print("Objective:", week.learning_objective)

        print("\nActivities:")
        for activity in week.activities:
            print("-", activity)

        print("\nResources:")
        for resource in week.resources:
            print("-", resource)

        print("\nEstimated Study Hours:", week.estimated_hours)
        print("Completion Criteria:", week.completion_criteria)

    print("\n--- FINAL RECOMMENDATION ---")
    print(result.final_recommendation)

    print("\n===================================================")
