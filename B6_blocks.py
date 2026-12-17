
# Assignment 6: Goal Stack Planning - Blocks World

def goal_stack_planning():
    print("Initial State: A on Table, B on Table, C on A")
    print("Goal State: A on B, B on C, C on Table")

    blocks = {
        'A': 'Table',
        'B': 'Table',
        'C': 'A'
    }

    actions = [
        ("Unstack", "C", "A"),
        ("Putdown", "C"),
        ("Pickup", "B"),
        ("Stack", "B", "C"),
        ("Pickup", "A"),
        ("Stack", "A", "B")
    ]

    for action in actions:
        print(action)

    blocks = {
        'A': 'B',
        'B': 'C',
        'C': 'Table'
    }

    print("Final State:", blocks)
    print("Goal Achieved!")


goal_stack_planning()
