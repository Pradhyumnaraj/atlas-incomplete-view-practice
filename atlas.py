

# Append to the supplied PR candidate after its original checks.
assert titles(select_tasks(TASKS, "all")) == [
    "Read brief", "Write plan", "Ask reviewer"
], "all view must retain completed tasks"
print("PASS: explicit all")
before = [task.copy() for task in TASKS]
select_tasks(TASKS)
assert TASKS == before, "selection must preserve stored records"
print("PASS: input preserved")
print("REVIEW FOLLOW-UP: 4 checks passed")
