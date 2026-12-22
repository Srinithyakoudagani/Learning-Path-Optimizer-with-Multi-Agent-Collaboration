
from typing import List, Optional

from pydantic import BaseModel, Field

from config import tavily_search
from safety.ethical_guardrail import check_resource_safety


class LearningResource(BaseModel):
    skill_name: str
    resource_title: str
    resource_url: str
    resource_type: str
    description: str
    difficulty_level: str


def resource_search_agent(
    skill_gaps,
    existing_skills: Optional[List] = None,
    experience_level="Beginner"
):
    print("\n[Agent 2] Resource Search Agent started...")

    all_resources = []
    search_targets = []
    seen_skills = set()

    # Add identified skill gaps
    search_targets.extend(skill_gaps)

    # Add existing skills that need improvement
    if existing_skills:
        for skill in existing_skills:
            if getattr(skill, "improvement_needed", False):
                search_targets.append(skill)

    # Remove duplicate skills
    unique_targets = []

    for skill in search_targets:
        skill_name = skill.skill_name.strip()

        if skill_name and skill_name.lower() not in seen_skills:
            seen_skills.add(skill_name.lower())
            unique_targets.append(skill_name)

    # Search resources using Tavily
    for skill_name in unique_targets:

        print(f"\nSearching resources for: {skill_name}")

        try:
            search_results = tavily_search.invoke({
                "query": (
                    f"{skill_name} beginner tutorial "
                    "official documentation practical exercises"
                )
            })

            raw_results = search_results.get("results", [])

            if not raw_results:
                print(f"No resources found for {skill_name}")
                continue

            verified_count = 0
            rejected_count = 0

            for item in raw_results:
                if verified_count >= 3:
                    break

                url = item.get("url", "").strip()
                title = item.get("title", "").strip()
                description = item.get("content", "").strip()

                # Accept only valid HTTPS search-result URLs
                if not url.startswith("https://"):
                    continue

                if not title or not description:
                    continue

                # Step 3: Check resource safety
                is_safe, safety_message = check_resource_safety(
                    title,
                    description
                )

                if not is_safe:
                    rejected_count += 1
                    print(
                        f"[Agent 2] Resource rejected: {title}"
                    )
                    print(f"Reason: {safety_message}")
                    continue

                # Identify resource type using the result title
                title_lower = title.lower()

                if any(word in title_lower for word in ["video", "youtube"]):
                    resource_type = "Video"
                elif any(word in title_lower for word in ["course", "class"]):
                    resource_type = "Course"
                elif any(word in title_lower for word in ["documentation", "docs"]):
                    resource_type = "Documentation"
                else:
                    resource_type = "Tutorial"

                resource = LearningResource(
                    skill_name=skill_name,
                    resource_title=title,
                    resource_url=url,
                    resource_type=resource_type,
                    description=description[:500],
                    difficulty_level=experience_level
                )

                all_resources.append(resource)
                verified_count += 1

            print(
                f"[Agent 2] Collected {verified_count} "
                f"safe resources for {skill_name}"
            )

            print(
                f"[Agent 2] Rejected {rejected_count} "
                f"unsafe resources for {skill_name}"
            )

        except Exception as error:
            print(
                f"[Agent 2] Search failed for {skill_name}: {error}"
            )

    print("\n[Agent 2] Resource search completed!")
    print(f"[Agent 2] Total resources collected: {len(all_resources)}")

    return all_resources


def display_resource_report(resources):
    print("\n========== RESOURCE SEARCH REPORT ==========")

    if not resources:
        print("No learning resources were found.")

    for resource in resources:
        print(f"\nSkill: {resource.skill_name}")
        print(f"Title: {resource.resource_title}")
        print(f"URL: {resource.resource_url}")
        print(f"Type: {resource.resource_type}")
        print(f"Difficulty: {resource.difficulty_level}")
        print(f"Description: {resource.description}")

    print("\n=============================================")
