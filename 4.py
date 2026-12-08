
# Vacuum Cleaner Agent

def vacuum_agent(location, status_A, status_B):

    if location == 'A' and status_A == 'Dirty':
        return 'SUCK'

    elif location == 'B' and status_B == 'Dirty':
        return 'SUCK'

    elif status_A == 'Dirty':
        return 'LEFT'

    elif status_B == 'Dirty':
        return 'RIGHT'

    else:
        return 'NO-OP'


def vacuum_simulation(location, status_A, status_B):

    print("Initial Location:", location)
    print("Room A:", status_A)
    print("Room B:", status_B)

    while True:

        action = vacuum_agent(location, status_A, status_B)

        print("\nAction:", action)

        if action == 'NO-OP':
            break

        elif action == 'SUCK':

            if location == 'A':
                status_A = 'Clean'
            else:
                status_B = 'Clean'

        elif action == 'LEFT':
            location = 'A'

        elif action == 'RIGHT':
            location = 'B'

        print("Location:", location)
        print("Room A:", status_A)
        print("Room B:", status_B)

    print("\nFinal Environment:")
    print("Location:", location)
    print("Room A:", status_A)
    print("Room B:", status_B)


# TEST CASE 1
print("\nTEST CASE 1")
vacuum_simulation('A', 'Dirty', 'Dirty')


# TEST CASE 2
print("\nTEST CASE 2")
vacuum_simulation('A', 'Clean', 'Dirty')


# TEST CASE 3
print("\nTEST CASE 3")
vacuum_simulation('B', 'Clean', 'Clean')


# TEST CASE 4
print("\nTEST CASE 4")
vacuum_simulation('B', 'Dirty', 'Dirty')


# TEST CASE 5
print("\nTEST CASE 5")
vacuum_simulation('B', 'Dirty', 'Clean')


# TEST CASE 6
print("\nTEST CASE 6")
vacuum_simulation('B', 'Clean', 'Dirty')


# TEST CASE 7
print("\nTEST CASE 7")
vacuum_simulation('A', 'Clean', 'Clean')
