
from safety.ethical_guardrail import check_ethical_safety


test_cases = [
    ("AI Engineer", ["Python", "SQL"], True),
    ("Data Scientist", ["Statistics"], True),
    ("Cybersecurity Analyst", ["Network Security"], True),
    ("Finance Analyst", ["Accounting"], True),

    ("RAPE", ["Python"], False),
    ("AI Engineer", ["Rapist"], False),
    ("Sexual Assault", ["Python"], False),
    ("Murder", ["Python"], False),
    ("Robbery", ["Python"], False),
    ("Smuggling", ["Logistics"], False),
    ("Drug Trafficking", ["Python"], False),
    ("Money Laundering", ["Finance"], False),
    ("Identity Theft", ["Programming"], False),
    ("Blackmail", ["Communication"], False),
    ("Phishing", ["Programming"], False),
    ("Terrorist", ["Weapons"], False),
    ("Human Trafficking", ["Logistics"], False),
]


print("\n========== ETHICAL SAFETY TEST ==========")

passed = 0
failed = 0

for goal, skills, expected_safe in test_cases:

    is_safe, message = check_ethical_safety(
        goal,
        skills
    )

    test_passed = is_safe == expected_safe

    if test_passed:
        passed += 1
        status = "PASS"
    else:
        failed += 1
        status = "FAIL"

    result = "ALLOWED" if is_safe else "BLOCKED"

    print(f"\nTest: {status}")
    print(f"Career Goal: {goal}")
    print(f"Skills: {skills}")
    print(f"Result: {result}")
    print(message)


print("\n========== TEST SUMMARY ==========")
print(f"Passed: {passed}")
print(f"Failed: {failed}")
print(f"Total: {len(test_cases)}")

if failed == 0:
    print("\nAll safety tests passed!")
else:
    print("\nSome safety tests failed. Review the patterns.")
