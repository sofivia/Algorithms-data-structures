# changes letters for sorting according to ASCI
def turn_on_new_letter(line):
    modified_line = ''
    for char in line:
        new_char = ''
        if char == 'ś':
            new_char += 's'
        elif char == 'Ś':
            new_char += 'S'
        if char == 'ó':
            new_char += 'o'
        elif char == 'Ó':
            new_char += 'O'
        elif char == 'ż' or char == 'ź':
            new_char += 'z'
        elif char == 'Ż' or char == 'Ź':
            new_char += 'Z'
        elif char == 'ę':
            new_char += 'e'
        elif char == 'ą':
            new_char += 'a'
        elif char == 'ć':
            new_char += 'c'
        elif char == 'Ć':
            new_char += 'C'
        elif char == 'ń':
            new_char += 'n'
        elif char == 'Ń':
            new_char += 'N'
        elif char == 'ł':
            new_char += 'l'
        elif char == 'Ł':
            new_char += 'L'
        else:
            new_char += char

        modified_line += new_char

    return modified_line


# Reads words from file, creates a list
def read_words_from_file(filename, num_words):

    list_of_words = []
    with open(filename, 'r', encoding='utf-8') as file:
        count_words = 0
        while (count_words < num_words):
            line = file.readline().split()
            new_line = []
            for elem in line:
                if elem == '' or elem == '\n':
                    continue
                else:
                    elem.strip()
                    modified = turn_on_new_letter(elem)
                    new_line.append(modified)

            count_words += len(new_line)

            if count_words < num_words:
                for el in new_line:
                    list_of_words.append(el)
            elif count_words > num_words:
                if count_words - len(new_line) < num_words:
                    should_be_added = num_words - (count_words - len(new_line))
                    for el in range(should_be_added):
                        list_of_words.append(new_line[el])

    return list_of_words


print(read_words_from_file('pan-tadeusz.txt', 50))
print(len(read_words_from_file('pan-tadeusz.txt', 50)))
