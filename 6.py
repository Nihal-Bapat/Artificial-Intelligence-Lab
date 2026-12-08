
import random
import math

# Objective function
def objective(x):
    return (x - 3) ** 2

# Simulated Annealing Algorithm
def simulated_annealing(initial_state, initial_temp,
                        cooling_rate, min_temp,
                        max_iterations, seed):

    random.seed(seed)

    current_state = initial_state
    current_cost = objective(current_state)

    best_state = current_state
    best_cost = current_cost

    temperature = initial_temp

    for i in range(max_iterations):

        if temperature <= min_temp:
            break

        # Generate a neighbouring state
        candidate_state = current_state + random.uniform(-1, 1)
        candidate_cost = objective(candidate_state)

        delta = candidate_cost - current_cost

        # Decide whether to accept the candidate
        if delta < 0:
            accept = True
        else:
            probability = math.exp(-delta / temperature)
            accept = random.random() < probability

        if accept:
            current_state = candidate_state
            current_cost = candidate_cost

        # Update best state
        if current_cost < best_cost:
            best_state = current_state
            best_cost = current_cost

        # Reduce temperature
        temperature *= cooling_rate

    return best_state, best_cost


# Test Cases
test_cases = [
    (3, 100, 0.95, 0.01, 500, 1),
    (-5, 100, 0.95, 0.01, 500, 42),
    (9, 100, 0.95, 0.01, 500, 7),
    (0, 1, 0.9, 0.01, 500, 10),
    (10, 100, 0.5, 0.01, 100, 21)
]

# Execute all test cases
for i, test in enumerate(test_cases, 1):

    initial, temp, rate, min_temp, iterations, seed = test

    best_x, best_value = simulated_annealing(
        initial, temp, rate, min_temp, iterations, seed
    )

    print("\nTest Case", i)
    print("Best State (x):", f"{best_x:.6f}")
    print("Minimum Function Value:", f"{best_value:.8f}")
