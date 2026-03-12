import time
# create 2 files: dictionary file and output file
print("Enter 12 letters for the field (4 sides with 3 letters each):")
field = input()
print("The calculation started. Please wait...")
dict_file = "words.txt"  # name of your dictionary
min_word_len = 3
max_words_in_sol = 7
new_letter_in_each_word = True


# converts input into 4 sides of the field and checks 12 unique letters
def parse_field(field_string):
    s = ""
    for ch in field_string:
        if ch.isalpha():
            s += ch.lower()
    if len(s) != 12:
        raise ValueError("Field must contain exactly 12 letters")
    if len(set(s)) != 12:
        raise ValueError("All letters in the field must be different")

    return [s[0:3], s[3:6], s[6:9], s[9:12]]


# reads dictionary from file and returns a list of words
def read_dict(path):
    words = []
    with open(path, "r") as f:
        for line in f:
            w = line.strip().lower()
            if w.isalpha():
                words.append(w)
    return words


# keeps only words that fit the field rules
def filter(field, array, min_len):
    side = {}
    for i in range(4):
        for ch in field[i]:
            side[ch] = i
    res = []
    for word in array:
        if len(word) < min_len:
            continue
        ok = True
        for ch in word:
            if ch not in side:
                ok = False
                break
        if not ok:
            continue
        for i in range(len(word) - 1):
            if side[word[i]] == side[word[i + 1]]:
                ok = False
                break
        if ok:
            res.append(word)
    return sorted(set(res))


# checks if there are no unused letters left
def is_ended(array, field):
    all_letters = set()
    for i in field:
        all_letters.add(i[0])
        all_letters.add(i[1])
        all_letters.add(i[2])
    used_letters = set()
    for word in array:
        for ch in word:
            used_letters.add(ch)
    return all_letters.issubset(used_letters)


# groups words by their starting letter for faster transitions
def build_start_map(words):
    start_map = {}
    for w in words:
        first = w[0]
        if first not in start_map:
            start_map[first] = []
        start_map[first].append(w)
    return start_map


# builds word chains and stores completed solutions
def dfs(path, used_letters, field, start_map, max_words, new_letter_in_each_word, solutions):
    if is_ended(path, field):
        solutions.add(tuple(path))
        return
    if max_words is not None and len(path) >= max_words:
        return
    last = path[-1][-1]
    if last not in start_map:
        return
    for nxt in start_map[last]:
        if new_letter_in_each_word:
            if set(nxt).issubset(used_letters):
                continue
        new_used = set(used_letters)
        for ch in nxt:
            new_used.add(ch)
        path.append(nxt)
        dfs(path, new_used, field, start_map, max_words, new_letter_in_each_word, solutions)
        path.pop()


# runs search for all solutions and returns the result
def find_solutions(field, words, max_words, new_letter_in_each_word):
    start_map = build_start_map(words)
    solutions = set()
    for w in words:
        dfs([w], set(w), field, start_map, max_words, new_letter_in_each_word, solutions)
    return sorted(solutions)


# writes found solutions to the output file
def write_solutions(solutions):
    filename = "output_" + time.strftime("%Y-%m-%d_%H-%M-%S") + f'max_words_in_sol = {max_words_in_sol}' + ".txt"
    with open(filename, "w") as f:
        for s in solutions:
            f.write(" ".join(s) + "\n")
    print("Solutions written to", filename)


# main function
def principal(parsed_field):
    words = read_dict(dict_file)
    words_filterd = filter(parsed_field, words, min_word_len)
    solutions = find_solutions(parsed_field, words_filterd, max_words_in_sol, new_letter_in_each_word)
    write_solutions(solutions)


principal(parse_field(field))