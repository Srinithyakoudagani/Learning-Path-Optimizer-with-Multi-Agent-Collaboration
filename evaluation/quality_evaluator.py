
def evaluate_learning_path(
    skill_result,
    resources,
    learning_path,
    available_hours
):
    """
    Evaluate the quality of the generated learning roadmap.
    Returns individual scores and an overall score.
    """

    print("\n========== QUALITY EVALUATION ==========")

    scores = {}

    # 1. Skill Coverage
    required_skills = {
        skill.skill_name.strip().lower()
        for skill in skill_result.missing_skills
    }

    covered_skills = {
        skill.strip().lower()
        for week in learning_path.weekly_plans
        for skill in week.skills
    }

    if required_skills:
        skill_coverage = (
            len(required_skills & covered_skills)
            / len(required_skills)
        ) * 100
    else:
        skill_coverage = 100

    scores["Skill Coverage"] = skill_coverage

    # 2. Resource Coverage
    resource_skills = {
        resource.skill_name.strip().lower()
        for resource in resources
    }

    if required_skills:
        resource_coverage = (
            len(required_skills & resource_skills)
            / len(required_skills)
        ) * 100
    else:
        resource_coverage = 100

    scores["Resource Coverage"] = resource_coverage

    # 3. Weekly Workload
    weekly_plans = learning_path.weekly_plans

    if weekly_plans:
        workload_checks = [
            week.estimated_hours <= available_hours
            and week.estimated_hours > 0
            for week in weekly_plans
        ]

        workload_score = (
            sum(workload_checks) / len(workload_checks)
        ) * 100
    else:
        workload_score = 0

    scores["Weekly Workload"] = workload_score

    # 4. Activity Completeness
    if weekly_plans:
        complete_weeks = sum(
            1 for week in weekly_plans
            if week.learning_objective.strip()
            and week.activities
            and week.completion_criteria.strip()
        )

        activity_score = (
            complete_weeks / len(weekly_plans)
        ) * 100
    else:
        activity_score = 0

    scores["Activity Completeness"] = activity_score

    # 5. Roadmap Duration
    duration_score = (
        100
        if len(weekly_plans) == 4
        and learning_path.total_duration_weeks == 4
        else 0
    )

    scores["Roadmap Duration"] = duration_score

    # Calculate overall score
    overall_score = sum(scores.values()) / len(scores)

    # Display report
    for metric, score in scores.items():
        print(f"{metric}: {score:.2f}%")

    print("----------------------------------------")
    print(f"Overall Quality Score: {overall_score:.2f}%")

    if overall_score >= 90:
        print("Quality Rating: Excellent")
    elif overall_score >= 75:
        print("Quality Rating: Good")
    elif overall_score >= 50:
        print("Quality Rating: Needs Improvement")
    else:
        print("Quality Rating: Poor")

    print("========================================")

    return {
        "scores": scores,
        "overall_score": overall_score
    }
