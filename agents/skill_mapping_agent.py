
from pydantic import BaseModel, Field
from typing import List
from langchain_core.prompts import ChatPromptTemplate

from config import llm


# 1. Structure for existing skills
class SkillAssessment(BaseModel):
    skill_name: str = Field(description="Name of the skill")
    current_level: str = Field(
        description="Beginner, Intermediate, Advanced, or Not known"
    )
    target_level: str = Field(
        description="Expected proficiency level"
    )
    improvement_needed: bool = Field(
        description="Whether the skill needs improvement"
    )


# 2. Structure for missing skills
class SkillGap(BaseModel):
    skill_name: str = Field(description="Missing skill name")
    importance: str = Field(
        description="High, Medium, or Low"
    )
    reason: str = Field(
        description="Why this skill is required"
    )
    prerequisite_skills: List[str] = Field(
        description="Skills to learn before this skill"
    )


# 3. Complete skill mapping output
class SkillMappingResult(BaseModel):
    career_goal: str
    experience_level: str
    existing_skills: List[SkillAssessment]
    missing_skills: List[SkillGap]
    summary: str


# 4. Create the agent prompt
skill_mapping_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are an expert Skill Mapping Agent
        in a multi-agent learning path optimization system.

        Your responsibility is to analyze a student's
        existing technical skills and career goal.

        Follow these instructions:

        1. Evaluate the student's existing skills.
        2. Identify skills that need improvement.
        3. Identify important missing skills.
        4. Assign importance as High, Medium, or Low.
        5. Identify prerequisite skills.
        6. Explain why each missing skill is needed.
        7. Do not assume the student knows skills
           that were not provided.
        8. Do not make unsupported claims about
           the student's abilities.
        9. Return a clear and realistic skill analysis.

        Use the requested structured output format.
        """
    ),
    (
        "human",
        """
        Analyze the following student profile.

        Career Goal: {career_goal}
        Experience Level: {experience_level}
        Existing Skills: {existing_skills}
        Study Time: {study_time}

        Identify the skill gaps required to reach
        the student's career goal.
        """
    )
])


# 5. Create Skill Mapping Agent
def skill_mapping_agent(
    career_goal,
    experience_level,
    existing_skills,
    study_time
):

    print("\n[Agent 1] Skill Mapping Agent started...")

    # Prepare student information
    prompt = skill_mapping_prompt.format_messages(
        career_goal=career_goal,
        experience_level=experience_level,
        existing_skills=", ".join(existing_skills),
        study_time=study_time
    )

    # Request structured output
    structured_llm = llm.with_structured_output(
        SkillMappingResult
    )

    result = structured_llm.invoke(prompt)

    print("[Agent 1] Skill analysis completed!")

    return result


# 6. Display the results
def display_skill_report(result):

    print("\n========== SKILL MAPPING REPORT ==========")

    print("\nCareer Goal:", result.career_goal)
    print("Experience Level:", result.experience_level)

    print("\n--- EXISTING SKILLS ---")

    for skill in result.existing_skills:
        print(f"\nSkill: {skill.skill_name}")
        print(f"Current Level: {skill.current_level}")
        print(f"Target Level: {skill.target_level}")
        print(
            f"Improvement Needed: {skill.improvement_needed}"
        )

    print("\n--- IDENTIFIED SKILL GAPS ---")

    for skill in result.missing_skills:
        print(f"\nSkill: {skill.skill_name}")
        print(f"Importance: {skill.importance}")
        print(f"Reason: {skill.reason}")
        print(
            f"Prerequisites: {', '.join(skill.prerequisite_skills)}"
        )

    print("\n--- SUMMARY ---")
    print(result.summary)

    print("\n==========================================")
