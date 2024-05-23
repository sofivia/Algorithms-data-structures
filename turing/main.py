import sys

def simulate_turing_machine(tape_str, transitions):
    tape = list(tape_str) + ['_']
    head_position = 0
    state = 'init'
    
    print_tape(tape, head_position, state)
    
    while True:
        current_symbol = tape[head_position]
        if (state, current_symbol) not in transitions:
            break
        
        new_symbol, direction, new_state = transitions[(state, current_symbol)]
        tape[head_position] = new_symbol
        state = new_state
        
        if direction == 'L':
            head_position -= 1
        elif direction == 'R':
            head_position += 1
        
        print_tape(tape, head_position, state)
        
        if state.startswith('halt'):
            break

def print_tape(tape, head_position, state):
    tape_str = ''.join(tape).rstrip('_')
    head_str = ' ' * head_position + '^'
    print(tape_str, state)
    print(head_str)


def load_transitions(file_path):
    transitions = {}
    with open(file_path, 'r') as file:
        for line in file:
            parts = line.strip().split()
            if len(parts) == 5:
                state, symbol, new_symbol, direction, new_state = parts
                transitions[(state, symbol)] = (new_symbol, direction, new_state)
    return transitions

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python3 main.py <tape> <transition_file>")
        sys.exit(1)

    tape_str = sys.argv[1]
    transition_file = sys.argv[2]

    transitions = load_transitions(transition_file)
    simulate_turing_machine(tape_str, transitions)

    
