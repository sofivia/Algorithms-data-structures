from io import StringIO
from contextlib import redirect_stdout
from main import simulate_turing_machine, load_transitions


def test_load_transitions(tmp_path):
    transitions_file = tmp_path / "transitions.txt"
    transitions_file.write_text("""\
init 0 1 R init
init 1 0 R halt
""")

    expected_transitions = {
        ('init', '0'): ('1', 'R', 'init'),
        ('init', '1'): ('0', 'R', 'halt')
    }

    transitions = load_transitions(transitions_file)
    assert transitions == expected_transitions


def test_simulate_turing_machine():
    transitions = {
        ('init', '0'): ('1', 'R', 'init'),
        ('init', '1'): ('0', 'R', 'halt')
    }

    tape_str = "0101"

    expected_output = """\
0101 init
^
1101 init
 ^
1001 halt
  ^
"""

    f = StringIO()
    with redirect_stdout(f):
        simulate_turing_machine(tape_str, transitions)
    out = f.getvalue()

    assert out == expected_output


def test_simulate_turing_machine_halt():
    transitions = {
        ('init', '0'): ('1', 'R', 'halt'),
        ('init', '1'): ('0', 'R', 'halt')
    }

    tape_str = "0101"

    expected_output = """\
0101 init
^
1101 halt
 ^
"""

    f = StringIO()
    with redirect_stdout(f):
        simulate_turing_machine(tape_str, transitions)
    out = f.getvalue()

    assert out == expected_output


def test_simulate_turing_machine_all_halt_states():
    transitions = {
        ('init', '0'): ('1', 'R', 'halt'),
        ('init', '1'): ('0', 'R', 'halt')
    }

    tape_str = "001"

    expected_output = """\
001 init
^
101 halt
 ^
"""

    f = StringIO()
    with redirect_stdout(f):
        simulate_turing_machine(tape_str, transitions)
    out = f.getvalue()

    assert out == expected_output


def parse_transitions(transition_data):
    transition_file = StringIO(transition_data)
    transitions = {}
    for line in transition_file:
        parts = line.strip().split()
        if len(parts) == 5:
            state, symbol, new_symbol, direction, new_state = parts
            transitions[(state, symbol)] = (new_symbol, direction, new_state)
    return transitions


def test_simulate_turing_machine_basic(capfd):
    tape_str = '01'
    transitions = {
        ('init', '0'): ('1', 'R', 'next'),
        ('next', '1'): ('0', 'L', 'init'),
        ('next', '_'): ('_', 'R', 'halt')
    }

    simulate_turing_machine(tape_str, transitions)

    out, err = capfd.readouterr()
    output_lines = out.strip().split('\n')

    expected_outputs = [
        ('01', 'init', '^'),
        ('11', 'next', ' ^'),
        ('10', 'init', '^'),
        ('1', 'halt', '  ^')
    ]

    for expected, actual in zip(expected_outputs, output_lines[::2]):
        tape, state = actual.split()
        head_indicator = output_lines[output_lines.index(actual) + 1]
        assert tape == expected[0]
        assert state == expected[1]
        assert head_indicator == expected[2]


def test_simulate_turing_machine_no_halt(capfd):
    tape_str = '01'
    transitions = {
        ('init', '0'): ('1', 'R', 'next'),
        ('next', '1'): ('0', 'L', 'init')
    }

    simulate_turing_machine(tape_str, transitions)

    out, err = capfd.readouterr()
    output_lines = out.strip().split('\n')

    expected_outputs = [
        ('01', 'init', '^'),
        ('11', 'next', ' ^'),
        ('10', 'init', '^'),
        ('11', 'next', ' ^'),
        ('10', 'init', '^ ')
    ]

    for expected, actual in zip(expected_outputs, output_lines[::2]):
        tape, state = actual.split()
        head_indicator = output_lines[output_lines.index(actual) + 1]
        assert tape == expected[0]
        assert state == expected[1]
        assert head_indicator == expected[2]


def test_simulate_turing_machine_invalid_transition(capfd):
    tape_str = '01'
    transitions = {
        ('init', '1'): ('0', 'R', 'next')
    }

    simulate_turing_machine(tape_str, transitions)

    out, err = capfd.readouterr()
    output_lines = out.strip().split('\n')

    expected_outputs = [
        ('01', 'init', '^')
    ]

    for expected, actual in zip(expected_outputs, output_lines[::2]):
        tape, state = actual.split()
        head_indicator = output_lines[output_lines.index(actual) + 1]
        assert tape == expected[0]
        assert state == expected[1]
        assert head_indicator == expected[2]


def test_simulate_turing_machine_multiple_halt_states(capfd):
    tape_str = '01'
    transitions = {
        ('init', '0'): ('1', 'R', 'next'),
        ('next', '1'): ('0', 'R', 'halt1'),
        ('halt1', '0'): ('1', 'L', 'halt2')
    }

    simulate_turing_machine(tape_str, transitions)

    out, err = capfd.readouterr()
    output_lines = out.strip().split('\n')

    expected_outputs = [
        ('01', 'init', '^'),
        ('11', 'next', ' ^'),
        ('10', 'halt1', '  ^'),
        ('11', 'halt2', ' ^')
    ]

    for expected, actual in zip(expected_outputs, output_lines[::2]):
        tape, state = actual.split()
        head_indicator = output_lines[output_lines.index(actual) + 1]
        assert tape == expected[0]
        assert state == expected[1]
        assert head_indicator == expected[2]


def test_simulate_turing_machine_custom_symbols(capfd):
    tape_str = 'ab'
    transitions = {
        ('init', 'a'): ('b', 'R', 'next'),
        ('next', 'b'): ('a', 'R', 'halt')
    }

    simulate_turing_machine(tape_str, transitions)

    out, err = capfd.readouterr()
    output_lines = out.strip().split('\n')

    expected_outputs = [
        ('ab', 'init', '^'),
        ('bb', 'next', ' ^'),
        ('ba', 'halt', '  ^')
    ]

    for expected, actual in zip(expected_outputs, output_lines[::2]):
        tape, state = actual.split()
        head_indicator = output_lines[output_lines.index(actual) + 1]
        assert tape == expected[0]
        assert state == expected[1]
        assert head_indicator == expected[2]


def test_simulate_turing_machine_custom_halt_states(capfd):
    tape_str = '101'
    transitions = {
        ('init', '1'): ('0', 'R', 'next'),
        ('next', '0'): ('1', 'R', 'halt1'),
        ('halt1', '1'): ('0', 'L', 'halt2')
    }

    simulate_turing_machine(tape_str, transitions)

    out, err = capfd.readouterr()
    output_lines = out.strip().split('\n')

    expected_outputs = [
        ('101', 'init', '^'),
        ('001', 'next', ' ^'),
        ('011', 'halt1', '  ^'),
        ('010', 'halt2', ' ^ ')
    ]

    for expected, actual in zip(expected_outputs, output_lines[::2]):
        tape, state = actual.split()
        head_indicator = output_lines[output_lines.index(actual) + 1]
        assert tape == expected[0]
        assert state == expected[1]
        assert head_indicator == expected[2]
